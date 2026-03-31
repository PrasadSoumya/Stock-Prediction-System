import yfinance as yf
import pandas as pd
import json

recent_tickers = ['AAPL', 'AMZN', 'GOOGL', 'UBER', 'TSLA', 'META']
df_recent = yf.download(tickers=recent_tickers, period='1d', interval='1d', group_by='ticker')

df_list = []
for ticker in recent_tickers:
    try:
        ticker_df = df_recent[ticker].copy()
        ticker_df.insert(0, "Ticker", ticker)
        df_list.append(ticker_df)
    except Exception as e:
        print("Error on", ticker, e)

if df_list:
    df = pd.concat(df_list, axis=0)
    df.reset_index(level=0, inplace=True)
    df['Date'] = df['Date'].astype(str)
    print("Columns:", list(df.columns))
    json_records = df.to_json(orient='records')
    recent_stocks = json.loads(json_records)
    print("Recent Stocks[0]:", recent_stocks[0])
