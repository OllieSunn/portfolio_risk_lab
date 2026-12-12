import sys

import numpy as np
from inputs import prices


def blocks(p):
    # Each ten-session block ends where the next one starts.
    edges = p[::10]
    r = edges[1:] / edges[:-1] - 1
    return r[:, 0] - r[:, 1]


def predict(history):
    x = history[:-1]
    y = history[1:]
    beta = np.cov(x, y)[0, 1] / x.var(ddof=1) if x.var() else 0
    intercept = y.mean() - beta * x.mean()
    return history.mean(), intercept + beta * history[-1]


def evaluate(spread):
    cut = int(len(spread) * 0.8)
    forecasts = [predict(spread[:i]) for i in range(cut, len(spread))]
    actual = spread[cut:]
    errors = np.array(forecasts) - actual[:, None]
    return np.sqrt(np.mean(errors**2, axis=0)), np.mean(abs(errors), axis=0)


def example():
    rng = np.random.default_rng(18)
    return 100 * np.cumprod(1 + rng.normal(0.0002, 0.017, (2001, 2)), axis=0)


if __name__ == "__main__":
    columns = ["NVDA_adj_close_usd", "AAPL_adj_close_usd"]
    p = prices(sys.argv[1], columns, 510) if len(sys.argv) > 1 else example()
    spread = blocks(p)
    print("Blocks, test blocks", len(spread), len(spread) - int(0.8 * len(spread)))
    print("Mean and AR(1), RMSE and MAE", evaluate(spread))
