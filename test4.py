import yfinance as yf
df1 = yf.download(tickers='AAPL', period='1d', interval='1d')
if isinstance(df1.columns, pd.MultiIndex):
    df1.columns = df1.columns.droplevel('Ticker') # or df1.columns = df1.columns.get_level_values(0) if Ticker is level 1
# Let's just drop the Ticker level if it exists.
