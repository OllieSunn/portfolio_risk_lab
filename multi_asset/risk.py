import numpy as np

ASSETS = ["SPY", "QQQ", "AGG", "GLD", "EEM"]
WEIGHTS = np.full(5, 0.20)
CAPITAL = 1_000_000


def fake_returns():
    rng = np.random.default_rng(52)
    common = rng.normal(size=(352, 1))
    noise = rng.normal(size=(352, 5))
    market = common * np.array([0.009, 0.011, -0.001, 0.001, 0.008])
    return market + noise * np.array([0.004, 0.007, 0.003, 0.009, 0.01])


def simulate(history, rng, days=1):
    # Independent zero-mean moves with fixed dollar exposures.
    cov = np.cov(history, rowvar=False)
    shocks = rng.multivariate_normal(np.zeros(5), days * cov, size=10000, method="cholesky")
    return -CAPITAL * (shocks @ WEIGHTS)


def measures(losses):
    v95, v99 = np.quantile(losses, [0.95, 0.99])
    es = np.mean(np.sort(losses)[-250:])
    return v95, v99, es


def backtest(returns):
    rng = np.random.default_rng(37)
    results = []
    for i in range(len(returns) - 100, len(returns)):
        past = returns[i - 252 : i]
        limit = measures(simulate(past, rng))[0]
        actual = -CAPITAL * (returns[i] @ WEIGHTS)
        results.append((limit, actual))
    return np.array(results)
