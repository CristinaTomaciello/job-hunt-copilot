import os

from dotenv import load_dotenv
from ollama import chat
from pydantic import BaseModel

load_dotenv()
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")


def chiedi(prompt: str, schema: type[BaseModel]) -> BaseModel:
    """Manda un prompt al modello e restituisce una risposta validata secondo lo schema."""
    risposta = chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        format=schema.model_json_schema(),  # obbliga il modello a rispondere in quel formato JSON
        options={"temperature": 0, "num_ctx": 8192},  # risposte stabili + contesto più lungo,         # risposte più stabili
    )
    return schema.model_validate_json(risposta.message.content)