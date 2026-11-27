import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Nifty 50", layout="wide")
st.title("📈 Nifty 50 Live Dashboard")

ticker = "^NSEI"
data = yf.download(ticker, period="1mo", interval="1d")

st.subheader("Last 1 Month Price")
st.line_chart(data['Close'])

st.subheader("Latest Data")
st.dataframe(data.tail(10))

if len(data) > 0:
    last = float(data['Close'].iloc[-1])
    st.metric("Current Nifty 50", f"{last:.2f}")
