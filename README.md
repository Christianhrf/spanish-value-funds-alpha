# Do Spanish Value Fund Managers Generate Alpha?

An analysis in Python of five Spanish value fund managers (Cobas, Azvalor, Magallanes, Bestinver and Horos) against their benchmarks. It asks whether they have outperformed after fees and on a risk-adjusted basis, and whether any outperformance survives once exposure to common factors (value, size, momentum) is controlled for.

## Project structure

| Notebook | Content | Status |
| --- | --- | --- |
| [`01_data_preparation.ipynb`](01_data_preparation.ipynb) | Clean prices, daily and monthly returns, risk-free rate, growth of €100 | Done |
| [`02_return_and_risk.ipynb`](02_return_and_risk.ipynb) | CAGR, volatility, Sharpe, Sortino, maximum drawdown, Calmar, risk-return map | Done |
| [`03_benchmark_comparison.ipynb`](03_benchmark_comparison.ipynb) | CAPM alpha and beta (Newey-West), tracking error, information ratio, up/down capture | Done |
| `04_consistency.ipynb` | Rolling 36-month Sharpe and alpha, calendar-year results | Planned |
| `05_factor_analysis.ipynb` | Fama-French four-factor regression | Planned |

Reusable metric functions (CAGR, volatility, Sharpe, Sortino, drawdown, CAPM regression, tracking error, capture ratios) are defined once in [`metrics.py`](metrics.py) and imported by the notebooks.

## Key results so far

Over June 2018 to November 2026, no fund beat the iShares MSCI World ETF on a risk-adjusted basis (Sharpe ratio 0.85 against 0.40–0.62). Azvalor had the highest return of all series (13.0% a year) and was the only fund to beat its own benchmark on Sharpe ratio, but with about 50% more volatility than the indices. See [Part 2](02_return_and_risk.ipynb) for details.

Against their own benchmarks, **no fund shows a statistically significant CAPM alpha** (all 95% confidence intervals include zero), over both the common period and each fund's full history. Azvalor has the best estimate (+5.3% a year) and the only attractive up/down capture profile. See [Part 3](03_benchmark_comparison.ipynb).

## Universe

| Fund | Official benchmark |
| --- | --- |
| Cobas Internacional FI (class C) | MSCI Europe |
| Azvalor Internacional FI | MSCI Europe |
| Magallanes European Equity FI (class M) | MSCI Europe |
| Bestinver Internacional FI | MSCI World |
| Horos Value Internacional FI | MSCI ACWI All Cap |

Passive alternative: iShares Core MSCI World UCITS ETF. Risk-free rate: 3-month Euribor.

## Data

Daily fund NAVs (Lipper) and MSCI Net Return index levels in EUR were downloaded from **LSEG Workspace** in December 2026. **The data is not included in this repository** because of LSEG licensing terms. To reproduce the analysis, export the same series from LSEG (codes are listed in the first notebook) into `datos_proyecto.xlsx` in the project folder.

## Tools

Python, pandas, NumPy, statsmodels, matplotlib, seaborn, plotly express.

```bash
pip install -r requirements.txt
```

## Author

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Christian%20Rodr%C3%ADguez%20Flores-0A66C2)](https://www.linkedin.com/in/christian-rodr%C3%ADguez-flores/)
