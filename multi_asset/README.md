# What might a bad day cost?

**Synthetic exercise.** On a fictional $1m portfolio the one-day 95% VaR is $10,446. The average of the worst 250 simulated losses is $14,639. The two measures use different confidence levels.

![One-day loss distribution](tail.png)

| Horizon | 95% VaR | 99% VaR | 97.5% ES |
|---|---:|---:|---:|
| 1 day | $10,446 | $14,524 | $14,639 |
| 10 days | $33,032 | $45,929 | $46,292 |

For each of the last 100 days of a 352-day sample I estimate covariance from the preceding 252 observations. Eight realised losses exceed the one-day 95% threshold. A hundred observations leave considerable uncertainty about the exception rate.

The table is a separate forecast after the last observation. Each exposure starts at $200,000. The model draws 10,000 zero-mean normal shocks using a Cholesky factor of the sample covariance (which must be positive definite) per forecast. The ten-day calculation assumes independent daily moves and unchanged dollar exposures. It omits compounding, liquidity costs and changes in correlation under stress.

From this folder, after [setup](../README.md), run `../.venv/bin/python run.py` and `../.venv/bin/python -m unittest`. See [calculations](risk.py) and [output](summary.csv).

For a private run pass a CSV path with columns `date,SPY,QQQ,AGG,GLD,EEM`. Use licensed adjusted closes on at least 353 common trading dates, ISO format, ascending. Check the calendar separately. Run in a disposable copy as local outputs replace the example. Keep prices and local outputs private.

This reconstruction uses fictional observations. The original ETF dataset was unavailable.
