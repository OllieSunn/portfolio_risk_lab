# When does an index hedge make a loss worse?

A rolling S&P 500 hedge cut annualised volatility from **28.64% to 21.83%**. The worst monthly loss still rose from **19.45% to 23.33%**. Those extremes occurred in different months. The comparison below holds the month fixed.

![January 1996 return contributions](attribution.png)

In January 1996 Adobe fell 45.16%. Its one-third weight accounted for 15.05 percentage points of the basket’s 17.69% loss. The index rose 3.26% against a short position of 1.73 times long capital, costing another 5.64 points. The short offset broad market exposure and left stock-specific risk in place.

## Measuring the trade-off

February 1995 to May 2022, 328 monthly observations. All returns use long capital as the denominator. Positive tail figures denote losses.

| Series | Annualised volatility | Realised market beta | Monthly 95% VaR | Monthly 95% ES |
|---|---:|---:|---:|---:|
| Equal-weight basket | 28.64% | 1.266 | 12.17% | 15.86% |
| After hedge and costs | 21.83% | −0.042 | 8.13% | 12.48% |

Each month starts with equal weights in Apple, Microsoft and Adobe. The hedge uses the slope from a regression with an intercept on the previous 60 monthly index returns. The initial window runs from February 1990 to January 1995. Short index P&L is minus that slope times the next index return. Costs equal five basis points times the absolute change in the hedge ratio, starting from zero. The table uses sample volatility times √12, full-period beta, the higher empirical 95th percentile of losses and the average of the 17 largest losses.

## Would a rolling limit have caught the losses?

![Monthly losses and lagged VaR](exceptions.png)

The rolling forecast uses the 57th smallest of the preceding 60 hedged losses. From February 2000 to May 2022, 17 of 268 losses strictly exceeded it (6.34% against a 5% reference). January 1996 predates the first forecast. This count alone cannot establish calibration.

## Reproduce

Use Python 3.12 in this directory. The sample is bundled with the pinned Matplotlib distribution. The script checks its SHA-256 hash, monthly continuity and positive prices, then excludes the incomplete June 2022 observation. No raw prices are included here.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r ../requirements.txt
.venv/bin/python run.py
.venv/bin/python -m unittest
```

[Summary](summary.csv) and both figures are regenerated. Tests perturb a current observation to check timing and verify costs, P&L and forecasts.

## Scope and contribution

My focus is explaining the difference between lower portfolio beta and a smaller realised loss. This AI-assisted reconstruction checks a previous research workbook against Matplotlib’s Stocks.csv sample (Yahoo Finance). The original workbook and research archive are excluded. The stocks were selected with hindsight. Index returns proxy a short position. Financing, basis, collateral and stock rebalancing costs are omitted. The sample does not establish live performance.
