import pandas as pd
import ta


def calculate_indicators(df):
    df = df.copy()

    df["EMA20"] = ta.trend.ema_indicator(df["Close"], window=20)
    df["EMA50"] = ta.trend.ema_indicator(df["Close"], window=50)

    df["RSI"] = ta.momentum.rsi(df["Close"], window=14)

    macd = ta.trend.MACD(df["Close"])
    df["MACD"] = macd.macd()
    df["MACD_SIGNAL"] = macd.macd_signal()

    bb = ta.volatility.BollingerBands(df["Close"])
    df["BB_HIGH"] = bb.bollinger_hband()
    df["BB_LOW"] = bb.bollinger_lband()

    return df


def technical_score(df):
    latest = df.iloc[-1]

    score = 0
    reasons = []

    if latest["EMA20"] > latest["EMA50"]:
        score += 25
        reasons.append("EMA20 above EMA50")

    if latest["RSI"] < 70:
        score += 20
        reasons.append("RSI below overbought")

    if latest["MACD"] > latest["MACD_SIGNAL"]:
        score += 25
        reasons.append("MACD bullish crossover")

    if latest["Close"] > latest["EMA20"]:
        score += 15
        reasons.append("Price above EMA20")

    if latest["Volume"] > df["Volume"].tail(20).mean():
        score += 15
        reasons.append("Volume above 20-day average")

    return {
        "score": score,
        "reasons": reasons
    }