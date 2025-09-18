import streamlit as st
import yfinance as yf
import plotly.graph_objs as go
import pandas as pd

st.title("📊 Real-Time Stock Market Dashboard")

ticker = st.text_input("Enter stock symbol (e.g. AAPL, TSLA, RELIANCE.NS):", "AAPL")

if st.button("Get Data"):
    data = yf.download(ticker, period="6mo", interval="1d")

    if data.empty:
        st.error("No data found. Try another symbol.")
    else:
        # Fix column names in case they are multi-level
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = [col[0] for col in data.columns]

        data = data.reset_index()

        st.write("### Stock Data (Last 5 Rows)")
        st.dataframe(data.tail())

        # Candlestick chart
        fig = go.Figure()

        fig.add_trace(go.Candlestick(
            x=data['Date'],
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name="Candlestick"
        ))

        # Line chart for closing price
        fig.add_trace(go.Scatter(
            x=data['Date'],
            y=data['Close'],
            mode="lines",
            line=dict(color="blue", width=1.5),
            name="Closing Price"
        ))

        fig.update_layout(
            title=f"Real-Time {ticker} Stock Chart (Candlestick + Closing Price)",
            xaxis_title="Date",
            yaxis_title="Price (in currency)",
            xaxis_rangeslider_visible=False
        )

        st.plotly_chart(fig, use_container_width=True)
