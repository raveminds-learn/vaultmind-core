"""
Embedding Generation

Calls nomic-embed-text via Ollama to generate local embeddings.
No external API is used.
"""

import os
import httpx

OLLAMA_URL  = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

def get_embedding(text: str) -> list[float]:
    response = httpx.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={"model": EMBED_MODEL, "prompt": text},
        timeout=60.0
    )
    response.raise_for_status()
    return response.json()["embedding"]
