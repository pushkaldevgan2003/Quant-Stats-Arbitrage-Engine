import pandas as pd

def compute_spread(y, x, hedge_ratio):
    return y - hedge_ratio * x

def zscore(series):
    return (series - series.mean()) / series.std()

def generate_signals(spread, entry=2.0, exit=0.5):
    z = zscore(spread)

    signals = pd.DataFrame(index=spread.index)
    signals["zscore"] = z
    signals["position"] = 0

    signals.loc[z > entry, "position"] = -1
    signals.loc[z < -entry, "position"] = 1
    signals.loc[abs(z) < exit, "position"] = 0

    signals["position"] = signals["position"].ffill()

    return signals