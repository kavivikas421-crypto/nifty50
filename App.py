import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.set_page_config(page_title="Nifty 50 Predictor Pro", layout="wide")
st.title("📈 Nifty 50 Predictor Pro")
st.caption("Demo Dashboard - Live Data")

def get_price(ticker):
    try:
        t = yf.Ticker(ticker)
        d = t.history(period="5d")
        d = d.dropna()
        if len(d) < 2:
            return None, None, None
        last = float(d['Close'].iloc[-1])
        prev = float(d['Close'].iloc[-2])
        high = float(d['High'].iloc[-1])
        low = float(d['Low'].iloc[-1])
        pct = (last-prev)/prev*100
        return last, pct, (high, low)
    except:
        return None, None, None

last, pct, hl = get_price("^NSEI")
if last is None:
    st.error("Data load aagala, Reboot pannu da")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Nifty 50", f"{last:,.2f}", f"{pct:+.2f}%")
c2.metric("High", f"{hl[0]:,.2f}")
c3.metric("Low", f"{hl[1]:,.2f}")

st.divider()
st.subheader("🔥 5 Leaders Status")

leaders = {
    "HDFCBANK.NS": "HDFC",
    "ICICIBANK.NS": "ICICI",
    "RELIANCE.NS": "Reliance",
    "BHARTIARTL.NS": "Bharti Airtel",
    "LT.NS": "L&T"
}

red_count = 0
green_count = 0
cols = st.columns(5)

for (ticker, name), col in zip(leaders.items(), cols):
    l, p, _ = get_price(ticker)
    if l is None:
        col.write(f"{name} - Loading...")
        continue
    if p < 0:
        red_count += 1
    else:
        green_count += 1
    col.metric(name, f"{l:,.2f}", f"{p:+.2f}%")

st.divider()
st.subheader("🎯 App Signal")
if red_count >= 4:
    st.success(f"PE BUY Signal - {red_count}/5 RED")
elif green_count >= 4:
    st.error(f"CE BUY Signal - {green_count}/5 GREEN")
else:
    st.warning(f"WAIT - Mixed Signal - {red_count}/5 RED, {green_count}/5 GREEN")

st.write(f"Predicted Move: {pct:+.2f}% | Target: {last + (last*pct/100):,.2f}")

st.subheader("📊 Nifty Chart - Last 5 Days")
hist = yf.Ticker("^NSEI").history(period="5d")
st.line_chart(hist['Close'])
