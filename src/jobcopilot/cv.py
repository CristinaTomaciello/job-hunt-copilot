from pathlib import Path

from pypdf import PdfReader


def leggi_cv(percorso: str | Path) -> str:
    """Estrae il testo da un CV in PDF."""
    reader = PdfReader(percorso)
    return "\n".join(pagina.extract_text() or "" for pagina in reader.pages)