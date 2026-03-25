import yfinance as yf
import pandas as pd

def fetch_data(tickers, start="2015-01-01", end="2024-01-01"):
    data = yf.download(tickers, start=start, end=end)["Close"]
    data = data.dropna()
    return data

def save_data(data, path="data/processed/prices.csv"):
    data.to_csv(path)

def load_data(path="data/processed/prices.csv"):
    return pd.read_csv(path, index_col=0, parse_dates=True)