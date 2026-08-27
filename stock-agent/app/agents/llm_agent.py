import os
from typing import Any
import requests


def _chat(prompt: str) -> str | None:
    response = requests.post(
        f"{os.getenv('OLLAMA_BASE_URL', 'http://127.0.0.1:11434')}/api/chat",
        json={
            "model": os.getenv("OLLAMA_MODEL", "llama3.2"),
            "messages": [
                {
                    "role": "system",
                    "content": "You are a cautious financial research assistant. Do not promise returns or provide personalized financial advice.",
                },
                {"role": "user", "content": prompt},
            ],
            "stream": False,
            "options": {"temperature": 0.2},
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def explain(market: dict[str, Any], recommendation: dict[str, Any], rag_context: dict[str, Any]) -> str | None:
    """Use a local Ollama model; deterministic agents still work without one."""
    try:
        return _chat(
            f"Market data: {market}\nRecommendation: {recommendation}\nFinance context: {rag_context}\n"
            "Explain the recommendation concisely using only this evidence."
        )
    except (requests.RequestException, KeyError, ValueError):
        return None


def answer_question(question: str, context: dict[str, Any]) -> str | None:
    try:
        return _chat(
            f"Question: {question}\nRetrieved finance context: {context}\n"
            "Answer using the retrieved context. State when the context is insufficient."
        )
    except (requests.RequestException, KeyError, ValueError):
        return None
