"""One row per trading date, one adjusted close per asset."""

import csv
from datetime import date

import numpy as np


def prices(path, columns, minimum):
    with open(path, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    dates = [date.fromisoformat(r["date"]) for r in rows]
    if dates != sorted(set(dates)) or len(rows) < minimum:
        raise ValueError(f"Need {minimum}+ unique, ascending dates")
    p = np.array([[float(r[k]) for k in columns] for r in rows])
    if not np.all(np.isfinite(p) & (p > 0)):
        raise ValueError("Check daily prices")
    return p
