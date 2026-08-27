import yfinance as yf
from app.analysis.technical import calculate_indicators, technical_score


def analyze_stock(symbol: str) -> dict:
    symbol = symbol.strip().upper()
    if not symbol:
        return {"error": "A stock symbol is required"}

    stock = yf.Ticker(symbol)
    df = stock.history(period="1y", auto_adjust=False)

    if df.empty:
        return {"error": f"No market data found for {symbol}"}

    df = calculate_indicators(df)
    valid = df.dropna(subset=["RSI", "EMA20", "EMA50", "MACD", "MACD_SIGNAL"])
    if valid.empty:
        return {"error": f"Not enough data to analyze {symbol}"}
    score = technical_score(valid)
    latest = valid.iloc[-1]
    previous = valid.iloc[-2] if len(valid) > 1 else latest
    change_percent = ((latest["Close"] - previous["Close"]) / previous["Close"]) * 100
    serialized = valid.tail(180).reset_index()
    serialized["Date"] = serialized["Date"].astype(str)

    return {
        "symbol": symbol,
        "price": round(latest["Close"], 2),
        "volume": int(latest["Volume"]),
        "rsi": round(latest["RSI"], 2),
        "ema20": round(latest["EMA20"], 2),
        "ema50": round(latest["EMA50"], 2),
        "macd": round(latest["MACD"], 4),
        "macd_signal": round(latest["MACD_SIGNAL"], 4),
        "change_percent": round(change_percent, 2),
        "trend": "bullish" if latest["EMA20"] > latest["EMA50"] else "bearish",
        "technical_score": score["score"],
        "reasons": score["reasons"],
        "history": serialized.to_dict(orient="records"),
    }