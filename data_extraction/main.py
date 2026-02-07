import yfinance as yf
import pandas as pd
import numpy as np

TICKER = "RELIANCE.NS"

data = yf.download(TICKER, period="59d", interval="5m")

if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

data["SMA_9"] = data["Close"].rolling(window=9).mean()
data["SMA_21"] = data["Close"].rolling(window=21).mean()

data["Signal"] = np.where(data["SMA_9"] > data["SMA_21"], 1.0, 0.0)
data["Log_Return"] = np.log(data["Close"] / data["Close"].shift(1))

data["Strategy_Return"] = data["Signal"] * data["Log_Return"].shift(-1)
print(data.tail())

print("Total Returns: ")
print(data[["Log_Return", "Strategy_Return"]].sum())
