import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Nifty 50 Live", layout="wide")
st.title("📈 Nifty 50 Live Dashboard")

ticker = "^NSEI"
data = yf.download(ticker, period="1mo", interval="1d", auto_adjust=True)

if data.empty:
    st.error("Data load aagala. Refresh pannu da.")
    st.stop()

if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

close = data['Close'].squeeze()
last = float(close.iloc[-1])
prev = float(close.iloc[-2])
change = last - prev
pct = (change / prev) * 100

c1, c2, c3 = st.columns(3)
c1.metric("Nifty 50", f"{last:,.2f}", f"{change:+.2f} ({pct:+.2f}%)")
c2.metric("High (Today)", f"{float(data['High'].iloc[-1]):,.2f}")
c3.metric("Low (Today)", f"{float(data['Low'].iloc[-1]):,.2f}")

st.line_chart(close)
st.subheader("Last 30 Days Data")
st.dataframe(data.tail(30))
