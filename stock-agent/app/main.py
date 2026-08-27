from fastapi import FastAPI
from dotenv import load_dotenv
from pydantic import BaseModel

from app.agents.market_agent import analyze_stock
from app.agents.decision_agent import recommend
from app.agents.llm_agent import answer_question, explain
from app.agents.rag_agent import answer as answer_finance_question

load_dotenv()

app = FastAPI(title="Stock Analyst API")


@app.get("/")
def home():
    return {"message": "Stock Analyst Running"}


@app.get("/analyze/{symbol}")
def analyze(symbol: str):
    market = analyze_stock(symbol)
    if "error" in market:
        return market
    recommendation = recommend(market)
    rag_context = answer_finance_question("technical indicators and investment risk")
    return {
        **market,
        "recommendation": recommendation,
        "llm_explanation": explain(market, recommendation, rag_context),
        "rag_context": rag_context,
    }


class FinanceQuestion(BaseModel):
    question: str


@app.post("/ask")
def ask_finance_question(payload: FinanceQuestion):
    context = answer_finance_question(payload.question)
    return {
        **context,
        "llm_answer": answer_question(payload.question, context),
    }