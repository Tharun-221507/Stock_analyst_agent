from pathlib import Path
import re


KNOWLEDGE_BASE = {
    "rsi": "RSI measures momentum from 0 to 100. Readings above 70 can indicate overbought conditions, while readings below 30 can indicate oversold conditions. RSI is not a timing guarantee.",
    "moving average": "A moving average smooths price data. When a shorter moving average is above a longer moving average, it can indicate positive momentum; confirmation from price and volume is useful.",
    "macd": "MACD compares moving averages to estimate momentum. MACD above its signal line is commonly interpreted as bullish momentum, but signals can lag and whipsaw.",
    "risk": "A stock recommendation is not personalized financial advice. Consider position sizing, diversification, liquidity, fees, taxes, and a predefined loss limit. Never invest money you cannot afford to lose.",
    "buy or sell": "Buy and sell decisions depend on objectives, time horizon, risk tolerance, valuation, and current information. A technical signal alone should not be treated as a guaranteed outcome.",
}


def retrieve(query: str, limit: int = 3) -> list[dict[str, str]]:
    """Retrieve the most relevant local finance notes using token overlap."""
    query_tokens = set(re.findall(r"[a-z0-9]+", query.lower()))
    ranked = []
    for topic, text in KNOWLEDGE_BASE.items():
        topic_tokens = set(topic.split())
        overlap = len(query_tokens & topic_tokens)
        if overlap or topic in query.lower():
            ranked.append((overlap, topic, text))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return [{"topic": topic, "content": text} for _, topic, text in ranked[:limit]]


def answer(query: str) -> dict:
    sources = retrieve(query)
    if not sources:
        sources = retrieve("risk")
    return {
        "query": query,
        "answer": " ".join(source["content"] for source in sources),
        "sources": [source["topic"] for source in sources],
    }
