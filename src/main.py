from src.data_loader import fetch_data
from src.cointegration import find_cointegrated_pairs, hedge_ratio
from src.signals import compute_spread, generate_signals
from src.backtester import backtest
from src.risk import sharpe_ratio, max_drawdown, volatility

import matplotlib.pyplot as plt

# Step 1: Load Data
tickers = [
    "HDFCBANK.NS", "ICICIBANK.NS",
    "AXISBANK.NS", "KOTAKBANK.NS"
]
data = fetch_data(tickers)

# Step 2: Find pairs
pairs = find_cointegrated_pairs(data)
print("Cointegrated Pairs:", pairs)

# Step 3: Pick one pair
y = data[pairs[0][0]]
x = data[pairs[0][1]]

# Step 4: Hedge Ratio
beta = hedge_ratio(y, x)

# Step 5: Spread
spread = compute_spread(y, x, beta)

# Step 6: Signals
signals = generate_signals(spread)

# Step 7: Backtest
result = backtest(y, x, beta, signals)

# Step 8: Metrics
print("Sharpe:", sharpe_ratio(result["strategy_returns"].dropna()))
print("Max Drawdown:", max_drawdown(result["cum_returns"]))
print("Volatility:", volatility(result["strategy_returns"].dropna()))

# Step 9: Plot
result["cum_returns"].plot(title="Strategy Performance")
plt.show()