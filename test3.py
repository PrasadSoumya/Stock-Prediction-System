import yfinance as yf
import pandas as pd

df1 = yf.download(tickers = 'AAPL', period='1d', interval='1d')
df2 = yf.download(tickers = 'AMZN', period='1d', interval='1d')
df3 = yf.download(tickers = 'GOOGL', period='1d', interval='1d')
df4 = yf.download(tickers = 'UBER', period='1d', interval='1d')
df5 = yf.download(tickers = 'TSLA', period='1d', interval='1d')
df6 = yf.download(tickers = 'TWTR', period='1d', interval='1d')

df1.insert(0, "Ticker", "AAPL")
df2.insert(0, "Ticker", "AMZN")
df3.insert(0, "Ticker", "GOOGL")
df4.insert(0, "Ticker", "UBER")
df5.insert(0, "Ticker", "TSLA")
df6.insert(0, "Ticker", "TWTR")

df = pd.concat([df1, df2, df3, df4, df5, df6], axis=0)
df.reset_index(level=0, inplace=True)
print("Columns after reset_index:")
print(list(df.columns))
print("Number of columns:", len(df.columns))
