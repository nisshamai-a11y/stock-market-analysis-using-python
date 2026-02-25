import yfinance as yf
import pandas as pd

data = yf.download("RELIANCE.NS", period="5y")
print(data.head())
print(data.columns)
print("Missing values:\n", data.isnull().sum())
data = data.dropna()
data.reset_index(inplace=True)
data['Date'] = pd.to_datetime(data['Date'])
data.set_index('Date', inplace=True)
data = data[['Open', 'High', 'Low', 'Close', 'Volume']]
print("\nCleaned data preview:")
print(data.head())

import matplotlib.pyplot as plt
plt.figure(figsize=(12, 6))
data['MA20'] = data['Close'].rolling(window=20).mean()
data['MA50'] = data['Close'].rolling(window=50).mean()
plt.plot(data.index, data['MA20'], label='20-Day MA')
plt.plot(data.index, data['MA50'], label='50-Day MA')

plt.title('RELIANCE Stock Price with Moving Average')
plt.xlabel('Date')
plt.ylabel('Price (INR)')
plt.legend()
plt.grid(True)

plt.show()

data['MA20'] = data['Close'].rolling(window=20).mean()
data['MA50'] = data['Close'].rolling(window=50).mean()

print("Moving averages added:")
print(data[['Close', 'MA20', 'MA50']].head(30))

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.plot(data.index, data['Close'], label='Close Price')
plt.plot(data.index, data['MA20'], label='20-Day Moving Average')
plt.plot(data.index, data['MA50'], label='50-Day Moving Average')

plt.title('RELIANCE Stock Price Trend')
plt.xlabel('Date')
plt.ylabel('Price (INR)')
plt.legend()
plt.grid(True)

plt.show()

data['Signal'] = 0
data.loc[data['MA20'] > data['MA50'], 'Signal'] = 1
data['Position'] = data['Signal'].diff()
print(data[['Close', 'MA20', 'MA50', 'Signal', 'Position']].tail(15))


plt.figure(figsize=(12, 6))
plt.plot(data.index, data['Close'], label='Close Price', alpha=0.5)
plt.plot(data.index, data['MA20'], label='MA20')
plt.plot(data.index, data['MA50'], label='MA50')

plt.scatter(data[data['Position'] == 1].index,
            data[data['Position'] == 1]['Close'],
            marker='^', color='green', label='Buy', s=100)

plt.scatter(data[data['Position'] == -1].index,
            data[data['Position'] == -1]['Close'],
            marker='v', color='red', label='Sell', s=100)

plt.legend()
plt.title('Buy & Sell Signals using Moving Average Crossover')
plt.show()

data['Daily_Return'] = data['Close'].pct_change()

data['Strategy_Return'] = data['Daily_Return'] * data['Signal'].shift(1)

data['Cumulative_Market_Return'] = (1 + data['Daily_Return']).cumprod()
data['Cumulative_Strategy_Return'] = (1 + data['Strategy_Return']).cumprod()

print("Final Market Return:", data['Cumulative_Market_Return'].iloc[-1])
print("Final Strategy Return:", data['Cumulative_Strategy_Return'].iloc[-1])


plt.figure(figsize=(12, 6))
plt.plot(data.index, data['Cumulative_Market_Return'], label='Market Return')
plt.plot(data.index, data['Cumulative_Strategy_Return'], label='Strategy Return')

plt.title('Market vs Strategy Performance')
plt.xlabel('Date')
plt.ylabel('Growth of ₹1')
plt.legend()
plt.grid(True)
plt.show()