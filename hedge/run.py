import csv

from charts import attribution, exceptions
from model import hedge, metrics
from prices import read_prices


def summary(rows):
    market = [month.market for month in rows]
    basket = [month.basket for month in rows]
    net = [month.net for month in rows]
    with open("summary.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(
            [
                "strategy",
                "annual_vol",
                "market_beta",
                "monthly_VaR95",
                "monthly_ES95",
                "worst_return",
            ]
        )
        out.writerow(["Unhedged", *metrics(basket, market)])
        out.writerow(["Hedged", *metrics(net, market)])


if __name__ == "__main__":
    months = list(hedge(read_prices()))
    summary(months)
    attribution(months)
    exceptions(months)
