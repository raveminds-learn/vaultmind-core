"""
Budget Agent

Handles spending analysis, cashflow tracking, savings goals,
and anomaly detection using MCP tools and RAG over transaction history.
"""

import os
import httpx
import json
from memory.lancedb_client import LanceDBClient
from memory.sqlite_client import SQLiteClient
from memory.embeddings import get_embedding

OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
LLM_MODEL  = os.getenv("LLM_MODEL", "mistral:instruct")

class BudgetAgent:

    def __init__(self):
        self.db     = SQLiteClient()
        self.vector = LanceDBClient(table_name="budget")

    def run(self, query: str, history: list) -> str:
        context    = self._retrieve_context(query)
        prompt     = self._build_prompt(query, context, history)
        response   = self._call_mistral(prompt)
        return response

    def _retrieve_context(self, query: str) -> str:
        embedding = get_embedding(query)
        results   = self.vector.search(embedding, limit=5)
        if not results:
            return "No relevant transaction history found."
        return "\n".join([r["text"] for r in results])

    def _build_prompt(self, query: str, context: str, history: list) -> str:
        return f"""You are a private financial assistant. You have access to the user's
transaction history below. Answer the question clearly and concisely.
Do not guess. If the data is insufficient, say so.
This is not financial advice — always recommend consulting a professional for
major decisions.

Transaction context:
{context}

User question: {query}
"""

    def _call_mistral(self, prompt: str) -> str:
        payload = {
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False
        }
        response = httpx.post(
            f"{OLLAMA_URL}/api/generate",
            json=payload,
            timeout=120.0
        )
        response.raise_for_status()
        return response.json().get("response", "No response received.")
