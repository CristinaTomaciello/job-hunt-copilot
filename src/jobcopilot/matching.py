from typing import Literal

from pydantic import BaseModel, Field

from jobcopilot.llm import chiedi


class Analisi(BaseModel):
    requisiti_soddisfatti: list[str] = Field(
        description="Requisiti dell'annuncio che il CV dimostra, ciascuno con l'evidenza presa dal CV"
    )
    requisiti_mancanti: list[str] = Field(
        description="Requisiti dell'annuncio (obbligatori o graditi) che il CV non dimostra"
    )
    ragionamento: str = Field(description="Valutazione complessiva in 2-3 frasi")
    punteggio: int = Field(ge=0, le=100, description="Compatibilità tra CV e annuncio, da 0 a 100")
    raccomandazione: Literal["candidati", "valuta", "lascia perdere"]


PROMPT = """Sei un recruiter esperto nel settore tech. Confronta il CV con l'annuncio di lavoro.
Sii onesto e preciso: non attribuire al candidato competenze che il CV non mostra.
Rispondi in italiano.

### CV
{cv}

### ANNUNCIO
{annuncio}
"""


def analizza(cv: str, annuncio: str) -> Analisi:
    return chiedi(PROMPT.format(cv=cv, annuncio=annuncio), Analisi)