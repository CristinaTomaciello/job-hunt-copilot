from pydantic import BaseModel

from jobcopilot.llm import chiedi


class InfoAnnuncio(BaseModel):
    ruolo: str
    seniority: str
    sede: str
    competenze_richieste: list[str]


annuncio = """Cerchiamo un Junior AI Engineer con conoscenze di Python, NLP e LLM.
Sede: Milano, modalità ibrida. Gradita esperienza con Hugging Face."""

risultato = chiedi(f"Estrai le informazioni da questo annuncio di lavoro:\n{annuncio}", InfoAnnuncio)
print(risultato)