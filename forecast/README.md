# Does the last return spread help predict the next one?

I started with a single test observation. One error tells me very little. This reconstruction repeats the comparison across the final fifth of the sample.

Every ten sessions I calculate the first stock’s ten-session return less the second stock’s return. Both use the same dates. I fit a straight line to successive spreads, using only completed blocks. The competing prediction is the mean of all previous blocks.

After [setup](../README.md), run `../.venv/bin/python run.py` and `../.venv/bin/python -m unittest` here. Output includes RMSE and mean absolute error in return units.

The default uses two fictional price series and 40 test blocks. RMSE is 7.89 percentage points for the mean and 7.68 for AR(1). With independent simulated moves, a small lead on one path is weak evidence.

For a private comparison, add a CSV path to the command. Columns are `date,NVDA_adj_close_usd,AAPL_adj_close_usd`. Check common trading dates before running. Use ascending ISO dates and 510 or more rows. Incomplete final blocks are discarded. Ten sessions may differ from a calendar fortnight.

This extends an earlier intraday exercise which used open-to-close returns. No competition entry or score is implied.
