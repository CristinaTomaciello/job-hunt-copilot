from typing import Literal

from pydantic import BaseModel, Field

from jobcopilot.llm import chiedi


# ---------- Cosa chiediamo all'LLM ----------

class Requisito(BaseModel):
    requisito: str = Field(
        description="Un singolo requisito specifico, es. 'Voto di laurea minimo 100/110' o 'Esperienza con LLM'"
    )
    tipo: Literal["obbligatorio", "gradito"] = Field(
        description="'gradito' per requisiti preferenziali e per le soft skill"
    )
    evidenza_nel_cv: str = Field(
        description="Il punto del CV che dimostra il requisito, oppure 'nessuna'"
    )
    soddisfatto: bool


class EstrazioneRequisiti(BaseModel):
    requisiti: list[Requisito]
    sintesi: str = Field(description="Valutazione complessiva del candidato per questo ruolo, in 2-3 frasi complete")


PROMPT = """Sei un recruiter esperto nel settore tech. Analizza l'annuncio e il CV.

Istruzioni:
1. Elenca UNO PER UNO i requisiti specifici dell'annuncio (titolo di studio, voto, tecnologie, esperienze, soft skill).
   NON usare i titoli delle sezioni dell'annuncio come requisiti.
2. Per ogni requisito cerca nel CV un'evidenza concreta e riportala. Se non c'è, scrivi 'nessuna' e segnalo come non soddisfatto.
3. Non attribuire al candidato nulla che il CV non dica esplicitamente.
Rispondi in italiano.

### ANNUNCIO
{annuncio}

### CV
{cv}
"""


# ---------- Cosa calcola il codice ----------

class Analisi(BaseModel):
    requisiti: list[Requisito]
    sintesi: str
    punteggio: int
    raccomandazione: Literal["candidati", "valuta", "lascia perdere"]


def calcola_punteggio(requisiti: list[Requisito]) -> int:
    """Percentuale pesata: gli obbligatori valgono il doppio dei graditi."""
    pesi = {"obbligatorio": 2, "gradito": 1}
    totale = sum(pesi[r.tipo] for r in requisiti)
    if totale == 0:
        return 0
    ottenuto = sum(pesi[r.tipo] for r in requisiti if r.soddisfatto)
    return round(100 * ottenuto / totale)


def decidi(requisiti: list[Requisito], punteggio: int) -> str:
    obbligatori_mancanti = [r for r in requisiti if r.tipo == "obbligatorio" and not r.soddisfatto]
    if not obbligatori_mancanti and punteggio >= 70:
        return "candidati"
    if len(obbligatori_mancanti) <= 1 and punteggio >= 50:
        return "valuta"
    return "lascia perdere"


def analizza(cv: str, annuncio: str) -> Analisi:
    estratto = chiedi(PROMPT.format(cv=cv, annuncio=annuncio), EstrazioneRequisiti)
    punteggio = calcola_punteggio(estratto.requisiti)
    return Analisi(
        requisiti=estratto.requisiti,
        sintesi=estratto.sintesi,
        punteggio=punteggio,
        raccomandazione=decidi(estratto.requisiti, punteggio),
    )