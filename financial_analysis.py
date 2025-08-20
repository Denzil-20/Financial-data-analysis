import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

# Choose stock symbol (e.g., AAPL for Apple, TSLA for Tesla)
stock_symbol = "AAPL"

# Download last 1 year of stock data
df = yf.download(stock_symbol, period="1y")

# Reset index so Date becomes a column
df = df.reset_index()

# Data Cleaning
df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
df = df.sort_values('Date')

# Calculate Daily Returns
df['Daily Return'] = df['Close'].pct_change()

# Moving Averages
df['MA_10'] = df['Close'].rolling(window=10).mean()
df['MA_50'] = df['Close'].rolling(window=50).mean()

# Save cleaned dataset
df.to_csv("stock_data_cleaned.csv", index=False)

# Visualization: Closing Price & Moving Averages
plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Close'], label="Closing Price")
plt.plot(df['Date'], df['MA_10'], label="10-day MA")
plt.plot(df['Date'], df['MA_50'], label="50-day MA")
plt.legend()
plt.title(f"{stock_symbol} Stock Price with Moving Averages")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.savefig("stock_price_ma.png")
plt.show()

# Visualization: Daily Returns
plt.figure(figsize=(10,5))
df['Daily Return'].hist(bins=50)
plt.title(f"{stock_symbol} Daily Returns Distribution")
plt.xlabel("Daily Return")
plt.ylabel("Frequency")
plt.savefig("daily_returns_hist.png")
plt.show()

df['Cumulative Return'] = (1 + df['Daily Return']).cumprod()
df[['Date', 'Cumulative Return']].plot(x='Date', y='Cumulative Return', figsize=(10,5), title=f"{stock_symbol} Cumulative Returns")

df['Volatility_20'] = df['Daily Return'].rolling(window=20).std()
df.plot(x='Date', y='Volatility_20', figsize=(10,5), title=f"{stock_symbol} 20-Day Rolling Volatility")

peer = yf.download("MSFT", period="1y")['Close'].pct_change()
corr = df['Daily Return'].corr(peer)
print(f"Correlation with MSFT: {corr:.2f}")

sharpe_ratio = df['Daily Return'].mean() / df['Daily Return'].std() * (252**0.5)
print(f"Sharpe Ratio: {sharpe_ratio:.2f}")

import mplfinance as mpf
mpf.plot(df.set_index('Date'), type='candle', volume=True, style='yahoo')
