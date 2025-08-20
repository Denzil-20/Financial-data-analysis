import yfinance as yf
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import mplfinance as mpf

# --- Download Data ---
ticker = "AAPL"
df = yf.download(ticker, period="6mo", interval="1d")

# --- Fix MultiIndex columns ---
if isinstance(df.columns, pd.MultiIndex):
    df.columns = [col[0] for col in df.columns]

# Reset index so Date becomes a column
df = df.reset_index()

# -----------------------
# 1. Closing Price Line Chart
# -----------------------
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=df, x="Date", y="Close", ax=ax, marker="o")
ax.set_title(f"{ticker} Closing Price (Last 6 Months)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("close_price.png")
plt.close()

# -----------------------
# 2. Volume Chart
# -----------------------
fig, ax = plt.subplots(figsize=(10, 5))
sns.barplot(data=df, x="Date", y="Volume", ax=ax, color="skyblue")
ax.set_title(f"{ticker} Trading Volume (Last 6 Months)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("volume.png")
plt.close()

# -----------------------
# 3. Moving Averages
# -----------------------
df["MA20"] = df["Close"].rolling(20).mean()
df["MA50"] = df["Close"].rolling(50).mean()

fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=df, x="Date", y="Close", ax=ax, label="Close")
sns.lineplot(data=df, x="Date", y="MA20", ax=ax, label="20-Day MA")
sns.lineplot(data=df, x="Date", y="MA50", ax=ax, label="50-Day MA")
ax.set_title(f"{ticker} Moving Averages")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("moving_averages.png")
plt.close()

# -----------------------
# 4. Candlestick Chart
# -----------------------
ohlc = df.set_index("Date")[["Open", "High", "Low", "Close", "Volume"]]
mpf.plot(ohlc, type="candle", volume=True, style="yahoo", savefig="candlestick.png")

print("✅ Dashboard charts generated: close_price.png, volume.png, moving_averages.png, candlestick.png")

import plotly.graph_objects as go

# Create candlestick chart with Plotly
fig = go.Figure(data=[go.Candlestick(
    x=df.index,
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close'],
    name="Candlestick"
)])

# Add moving averages
df['MA20'] = df['Close'].rolling(window=20).mean()
df['MA50'] = df['Close'].rolling(window=50).mean()

fig.add_trace(go.Scatter(x=df.index, y=df['MA20'], mode='lines', name='20-Day MA'))
fig.add_trace(go.Scatter(x=df.index, y=df['MA50'], mode='lines', name='50-Day MA'))

# Save chart as HTML
fig.write_html("candlestick.html")
