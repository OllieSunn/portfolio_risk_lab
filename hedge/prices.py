"""Rebuild monthly returns from the package sample. No network calls."""

import csv
import hashlib
import math
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")


def read_prices():
    source = Path(mpl.get_data_path()) / "sample_data" / "Stocks.csv"
    if (
        hashlib.sha256(source.read_bytes()).hexdigest()
        != "ef6f3bf1a64d5c6c5de702ef154c3fae78fe9df83882ab6bb9c6638bec3cdf47"
    ):
        raise ValueError("Different snapshot. Check requirements.txt.")
    with source.open() as f:
        rows = [
            r
            for r in csv.DictReader(line for line in f if not line.startswith("#"))
            if r["Date"].endswith("-01") and r["Date"] < "2022-06-01"
        ]
    return monthly_returns(rows)


def monthly_returns(rows):
    prices = []
    for i, r in enumerate(rows):
        assert r["Date"] == f"{1990+i//12}-{i%12+1:02}-01"
        p = [float(r[k]) for k in ("AAPL", "MSFT", "ADBE", "^GSPC")]
        assert min(p) > 0 and all(map(math.isfinite, p))
        prices.append((r["Date"][:7], p))
    return [
        (date, *[v / u - 1 for u, v in zip(prev, cur)])
        for (_, prev), (date, cur) in zip(prices, prices[1:])
    ]
