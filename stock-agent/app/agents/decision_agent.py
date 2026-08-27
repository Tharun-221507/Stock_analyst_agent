from typing import Any


def recommend(market: dict[str, Any], question: str = "") -> dict[str, Any]:
    score = market["technical_score"]
    rsi = market["rsi"]
    trend = market["trend"]

    if score >= 70 and trend == "bullish" and rsi < 70:
        action = "BUY"
        confidence = min(95, 55 + score // 4)
    elif score <= 35 or (trend == "bearish" and rsi > 70):
        action = "SELL"
        confidence = min(90, 55 + (100 - score) // 4)
    else:
        action = "HOLD"
        confidence = 55

    return {
        "action": action,
        "confidence": confidence,
        "rationale": market["reasons"],
        "risk_note": "Informational analysis only; not personalized financial advice. Validate the data and consider your own risk tolerance before trading.",
        "question": question,
    }
