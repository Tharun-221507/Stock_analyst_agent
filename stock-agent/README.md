# Stock Analyst Agent

A local multi-agent stock research prototype using Yahoo Finance, technical indicators, Ollama, FastAPI, and Streamlit.

## Agents

- **Market agent**: downloads recent OHLCV data and calculates EMA20, EMA50, RSI, MACD, and volume signals.
- **Decision agent**: converts the technical score into BUY, SELL, or HOLD with confidence and risk notes.
- **RAG agent**: retrieves relevant finance guidance from the local knowledge base.
- **Ollama agent**: explains the evidence or answers finance questions using a local model.

## Setup

From PowerShell:

```powershell
cd E:\SAR\stock-agent
E:\SAR\venv\Scripts\python.exe -m pip install -r requirements.txt
ollama serve
ollama pull llama3.2
```

The Ollama settings are in `.env`:

```env
OLLAMA_BASE_URL=http://127.0.0.1:11434
OLLAMA_MODEL=llama3.2
```

## Run

Start the API in one terminal:

```powershell
cd E:\SAR\stock-agent
E:\SAR\venv\Scripts\uvicorn.exe app.main:app --reload
```

Start the dashboard in another terminal:

```powershell
cd E:\SAR\stock-agent
E:\SAR\venv\Scripts\streamlit.exe run streamlit/dashboard.py
```

Open `http://localhost:8501` for the dashboard or `http://127.0.0.1:8000/docs` for the API docs.

## API

Analyze a symbol:

```text
GET /analyze/AAPL
```

Ask a finance question:

```json
POST /ask
{"question":"What does RSI below 30 mean?"}
```

This is research assistance, not personalized financial advice or an automated trading system. Yahoo Finance data may be delayed and should not be used as a guaranteed real-time execution feed.
