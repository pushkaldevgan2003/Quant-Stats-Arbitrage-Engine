import pandas as pd

def backtest(y, x, hedge_ratio, signals):
    df = pd.DataFrame(index=y.index)
    df["y"] = y
    df["x"] = x
    df["spread"] = y - hedge_ratio * x
    df["position"] = signals["position"]

    df["returns"] = df["spread"].pct_change()
    df["strategy_returns"] = df["returns"] * df["position"].shift(1)

    df["cum_returns"] = (1 + df["strategy_returns"]).cumprod()

    return df