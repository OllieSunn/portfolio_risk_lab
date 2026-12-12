# Portfolio risk in Python

[Start with the hedge calculation](hedge/model.py) · [See the tests](hedge/test_run.py) · [Run the monthly example](hedge/run.py)

I wanted to check whether a rolling hedge was using information that would have been available at the time. The slice ends at the start of the month being tested.

```python
beta = st.linear_regression(market[i - WINDOW : i], basket[i - WINDOW : i]).slope
result = pnl(data[i], beta, previous_beta, var_forecast(losses))
```

Change the return in the forecast month. The P&L should change, but the hedge ratio and forecast should stay the same. [test_timing](hedge/test_run.py) checks exactly that.

| Calculation | Where to look |
|---|---|
| Read the sample and exclude the incomplete month | [prices.py](hedge/prices.py) |
| Estimate beta, charge turnover and compare the loss with VaR | [model.py](hedge/model.py) |
| Simulate correlated shocks and roll the covariance window | [risk.py](multi_asset/risk.py) |
| Compare an AR(1) forecast with the past average | [forecast/run.py](forecast/run.py) |

## Monthly research note

**The hedge lowered annualised volatility from 28.64% to 21.83%. Why did it make the worst month worse?**

![January 1996 P&L](hedge/attribution.png)

In January 1996 the market rose 3.26%. A short index position worth 1.73 times the long portfolio lost 5.64% of long capital. At the same time, Adobe fell 45.16%. That single holding contributed 15.05 percentage points of loss. I would check the largest individual positions before increasing the index hedge.

[Read the full case](hedge/README.md) · [See the calculations](hedge/model.py) · [Compare the results](hedge/summary.csv)

### Two different checks

I first checked whether the hedge reduced exposure over 328 months. I then looked at the months when the loss exceeded an estimate made before the month began. The first estimate needs 60 hedged returns, so the January 1996 loss falls outside this second check.

![Hedged monthly losses and historical VaR](hedge/exceptions.png)

### Other exercises

- [Five-asset simulation](multi_asset/README.md) uses fictional daily returns to compare a loss threshold with the average loss in the tail.
- [Forecast exercise](forecast/README.md) asks whether a lagged return spread improves on the expanding mean over ten trading sessions.

Each exercise has its own inputs and horizon. The results are research simulations.

### Run locally

From the repository root, use Python 3.12. On Windows use the corresponding executable under .venv/Scripts.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
for case in hedge multi_asset forecast
do
  (cd "$case" && ../.venv/bin/python run.py && ../.venv/bin/python -m unittest)
done
```

The monthly case reconstructs a research workbook. Its figures were checked against the saved monthly rows. The other exercises are new AI-assisted implementations. No external data service is contacted during these runs.
