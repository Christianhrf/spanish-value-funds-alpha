# Do Spanish Value Fund Managers Generate Alpha?

An analysis in Python of five Spanish value fund managers (Cobas, Azvalor, Magallanes, Bestinver and Horos) against their benchmarks. It asks whether they have outperformed after fees and on a risk-adjusted basis, and whether any outperformance survives once exposure to common factors (value, size, momentum) is controlled for.

## Project structure

| Notebook | Content | Status |
| --- | --- | --- |
| [`01_data_preparation.ipynb`](01_data_preparation.ipynb) | Clean prices, daily and monthly returns, risk-free rate, growth of €100 | Done |
| `02_return_and_risk.ipynb` | CAGR, volatility, Sharpe, Sortino, maximum drawdown, risk-return map | Planned |
| `03_benchmark_comparison.ipynb` | CAPM alpha and beta, tracking error, information ratio, up/down capture | Planned |
| `04_consistency.ipynb` | Rolling 36-month Sharpe and alpha, calendar-year results | Planned |
| `05_factor_analysis.ipynb` | Fama-French four-factor regression | Planned |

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

Python, pandas, NumPy, matplotlib, seaborn, plotly express. statsmodels and SciPy will be added in later parts.

```bash
pip install -r requirements.txt
```

## Author

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Christian%20Rodr%C3%ADguez%20Flores-0A66C2)](https://www.linkedin.com/in/christian-rodr%C3%ADguez-flores/)
