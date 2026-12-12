import csv
import sys

import numpy as np
from charts import chart
from inputs import prices
from risk import ASSETS, backtest, fake_returns, measures, simulate

if __name__ == "__main__":
    returns, label = fake_returns(), "Synthetic returns (seed 52)"
    if len(sys.argv) > 1:
        p = prices(sys.argv[1], ASSETS, 353)
        returns, label = p[1:] / p[:-1] - 1, "Local input"
    with open("summary.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["source", "days", "VaR95_USD", "VaR99_USD", "ES975_USD"])
        for days in [1, 10]:
            losses = simulate(returns[-252:], np.random.default_rng(90), days)
            writer.writerow([label, days, *measures(losses)])
            if days == 1:
                chart(losses, label)
    limit, actual = backtest(returns).T
    print(label, "One-day exceptions:", sum(actual > limit), "of 100")
