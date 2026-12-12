"""One row per month. Returns and P&L are fractions of long capital."""

import math
import statistics as st
from collections import namedtuple

Month = namedtuple(
    "Month", "date apple microsoft adobe market beta basket short cost net loss var exception"
)
WINDOW = 60
COST = 0.0005


def var_forecast(losses):
    if len(losses) < WINDOW:
        return None
    # The 57th smallest loss in the last 60 observations.
    return sorted(losses[-WINDOW:])[56]


def pnl(row, beta, previous_beta, limit):
    date, apple, microsoft, adobe, market = row
    basket = st.mean([apple, microsoft, adobe])
    short = -beta * market
    cost = -COST * abs(beta - previous_beta)
    net = basket + short + cost
    exception = None if limit is None else int(-net > limit)
    return Month(*row, beta, basket, short, cost, net, -net, limit, exception)


def hedge(data):
    market = [row[-1] for row in data]
    basket = [st.mean(row[1:4]) for row in data]
    previous_beta = 0
    losses = []
    for i in range(WINDOW, len(data)):
        # The current month must stay outside both estimation windows.
        beta = st.linear_regression(market[i - WINDOW : i], basket[i - WINDOW : i]).slope
        result = pnl(data[i], beta, previous_beta, var_forecast(losses))
        yield result
        losses.append(result.loss)
        previous_beta = beta


def metrics(returns, market):
    losses = sorted(-r for r in returns)
    n = len(losses)
    annual_vol = st.stdev(returns) * math.sqrt(12)
    beta = st.linear_regression(market, returns).slope
    var = losses[math.ceil(0.95 * (n - 1))]
    es = st.mean(losses[-math.ceil(0.05 * n) :])
    return annual_vol, beta, var, es, min(returns)
