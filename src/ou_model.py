import numpy as np

def estimate_ou_params(spread):
    spread_lag = spread.shift(1).dropna()
    spread = spread.loc[spread_lag.index]

    beta = np.polyfit(spread_lag, spread, 1)
    theta = -np.log(beta[0])
    mu = beta[1] / (1 - beta[0])
    sigma = np.std(spread - (beta[0]*spread_lag + beta[1]))

    return theta, mu, sigma