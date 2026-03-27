# 📈 Quant Statistical Arbitrage Engine

A production-grade statistical arbitrage system that identifies cointegrated pairs, models mean reversion, and backtests trading strategies using real market data.

---

## 🚀 Overview

This project implements a **pairs trading strategy** based on:

- Cointegration (Engle-Granger Test)
- Hedge Ratio Estimation
- Mean Reversion Signals (Z-score)
- Backtesting Engine
- Risk Metrics (Sharpe Ratio, Drawdown)

---

## 🧠 Strategy Logic

1. Fetch historical price data using Yahoo Finance
2. Identify cointegrated pairs using statistical tests
3. Estimate hedge ratio using OLS regression
4. Construct spread:
   
   Spread = S1 - β * S2

5. Normalize spread using Z-score
6. Generate signals:
   - Buy when Z < -2
   - Sell when Z > 2
7. Backtest performance

---

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- Statsmodels
- Matplotlib
- yfinance

---