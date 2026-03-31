import yfinance as yf
data = yf.download(tickers=['AAPL', 'AMZN'], group_by='ticker', period='1mo', interval='1d')
print("COLUMNS:")
print(data.columns.tolist())
