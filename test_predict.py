import yfinance as yf
import pandas as pd
import numpy as np
from sklearn import preprocessing, model_selection, svm
from sklearn.linear_model import LinearRegression

ticker_value = 'AAPL'
number_of_days = 5

df_ml = yf.download(tickers = ticker_value, period='3mo', interval='1d')
df_ml = df_ml[['Close']]
forecast_out = int(number_of_days)
df_ml['Prediction'] = df_ml[['Close']].shift(-forecast_out)

print("Before drop")
try:
    X = np.array(df_ml.drop(['Prediction'],1))
    print("Drop succeeded!")
except Exception as e:
    import traceback
    traceback.print_exc()

X = np.array(df_ml.drop(['Prediction'], axis=1))
X = preprocessing.scale(X)
X_forecast = X[-forecast_out:]
X = X[:-forecast_out]
y = np.array(df_ml['Prediction'])
y = y[:-forecast_out]
X_train, X_test, y_train, y_test = model_selection.train_test_split(X, y, test_size = 0.2)
clf = LinearRegression()
clf.fit(X_train,y_train)
confidence = clf.score(X_test, y_test)
print("Confidence:", confidence)
