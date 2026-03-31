import yfinance as yf
data = yf.download('AAPL', period='1d', interval='1d')
print("Columns list:")
print(data.columns.tolist())
data2 = yf.download(['AAPL', 'AMZN'], group_by='ticker', period='1d', interval='1d')
print("Columns list 2:")
print(data2.columns.tolist())
