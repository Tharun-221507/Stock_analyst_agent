import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Stock Analyst", layout="wide")
st.title("Stock Analyst")
api_url = st.sidebar.text_input("API URL", "http://127.0.0.1:8000")

symbol = st.text_input("Stock symbol", "RELIANCE.NS").strip().upper()
if st.button("Analyze", type="primary"):
    try:
        response = requests.get(f"{api_url}/analyze/{symbol}", timeout=30)
        response.raise_for_status()
        data = response.json()
        if "error" in data:
            st.error(data["error"])
        else:
            recommendation = data["recommendation"]
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Price", f"{data['price']}", f"{data['change_percent']}%")
            c2.metric("Signal", recommendation["action"])
            c3.metric("Confidence", f"{recommendation['confidence']}%")
            c4.metric("Technical score", data["technical_score"])
            st.info(recommendation["risk_note"])
            st.subheader("Evidence")
            for reason in data["reasons"]:
                st.write(f"- {reason}")
            if data.get("llm_explanation"):
                st.subheader("LLM explanation")
                st.write(data["llm_explanation"])
            df = pd.DataFrame(data["history"])
            fig = go.Figure()
            for column in ("Close", "EMA20", "EMA50"):
                fig.add_trace(go.Scatter(x=df["Date"], y=df[column], name=column))
            st.plotly_chart(fig, use_container_width=True)
    except requests.RequestException as error:
        st.error(f"API request failed: {error}")

st.divider()
st.subheader("Ask the finance agent")
question = st.text_input("Question", "What does RSI below 30 mean?")
if st.button("Ask"):
    try:
        response = requests.post(f"{api_url}/ask", json={"question": question}, timeout=15)
        response.raise_for_status()
        answer = response.json()
        st.write(answer.get("llm_answer") or answer["answer"])
        st.caption(f"Sources: {', '.join(answer['sources'])}")
    except requests.RequestException as error:
        st.error(f"API request failed: {error}")