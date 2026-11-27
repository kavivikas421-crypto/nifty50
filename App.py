import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Nifty 50 Predictor Pro", layout="wide")

st.title("📈 Nifty 50 Predictor Pro")
st.caption("Demo Dashboard - Live Data")

# Nifty Data
nifty = yf.download("^NSEI", period="5d", interval="1d", auto_adjust=True)
if isinstance(nifty.columns, pd.MultiIndex):
    nifty.columns = nifty.columns.get_level_values(0)

close = nifty['Close'].squeeze()
last = float(close.iloc[-1])
prev = float(close.iloc[-2])
chg = last - prev
pct = (chg/prev)*100

c1, c2, c3 = st.columns(3)
c1.metric("Nifty 50", f"{last:,.2f}", f"{chg:+.2f} ({pct:+.2f}%)")
c2.metric("High", f"{float(nifty['High'].iloc[-1]):,.2f}")
c3.metric("Low", f"{float(nifty['Low'].iloc[-1]):,.2f}")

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
cols = st.columns(5)

for (ticker, name), col in zip(leaders.items(), cols):
    try:
        d = yf.download(ticker, period="5d", interval="1d", auto_adjust=True)
        if isinstance(d.columns, pd.MultiIndex):
            d.columns = d.columns.get_level_values(0)
        c = d['Close'].squeeze()
        l = float(c.iloc[-1])
        p = float(c.iloc[-2])
        p_pct = ((l-p)/p)*100
        if p_pct < 0:
            red_count += 1
        col.metric(name, f"{l:,.2f}", f"{p_pct:+.2f}%")
    except:
        col.write(f"{name} - No Data")

st.divider()

# Signal Logic
st.subheader("🎯 App Signal")
if red_count >= 4:
    st.success(f"PE BUY Signal - {red_count}/5 RED")
    st.write(f"Predicted Move: {pct:.2f}% | Target: {last + (last*pct/100):,.2f}")
elif red_count <= 1:
    st.error(f"CE BUY Signal - {5-red_count}/5 GREEN")
else:
    st.warning(f"WAIT - Mixed Signal - {red_count}/5 RED")

st.subheader("📊 Nifty Chart - Last 5 Days")
st.line_chart(close)
st.dataframe(nifty.tail(5))
