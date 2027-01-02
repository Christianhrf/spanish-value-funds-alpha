"""
Performance and risk metrics used across the project.

Every function works on a pandas Series (one fund) or a DataFrame
(one column per fund). Returns are simple periodic returns (0.01 = 1%).
`periods` is the number of observations per year: 12 for monthly data.
"""
import numpy as np
import pandas as pd


def cagr(returns, periods=12):
    """Compound annual growth rate."""
    growth = (1 + returns).prod()
    n_years = len(returns) / periods
    return growth ** (1 / n_years) - 1


def ann_volatility(returns, periods=12):
    """Annualized standard deviation of returns."""
    return returns.std() * np.sqrt(periods)


def excess_returns(returns, rf):
    """Returns minus the risk-free rate, aligned by date."""
    return returns.sub(rf, axis=0)


def sharpe_ratio(returns, rf, periods=12):
    """Annualized mean excess return divided by annualized volatility."""
    excess = excess_returns(returns, rf)
    return excess.mean() * periods / ann_volatility(returns, periods)


def downside_deviation(returns, rf, periods=12):
    """Annualized root-mean-square of negative excess returns (target = risk-free rate)."""
    downside = excess_returns(returns, rf).clip(upper=0)
    return np.sqrt((downside ** 2).mean()) * np.sqrt(periods)


def sortino_ratio(returns, rf, periods=12):
    """Annualized mean excess return divided by downside deviation."""
    excess = excess_returns(returns, rf)
    return excess.mean() * periods / downside_deviation(returns, rf, periods)


def drawdown(prices):
    """Percentage below the running peak (0 at a new high, negative otherwise)."""
    return prices / prices.cummax() - 1


def max_drawdown(prices):
    """Worst peak-to-trough fall."""
    return drawdown(prices).min()


def calmar_ratio(returns, prices, periods=12):
    """CAGR divided by the absolute maximum drawdown."""
    return cagr(returns, periods) / max_drawdown(prices).abs()


def drawdown_details(prices):
    """
    Peak, trough and recovery dates of the maximum drawdown of each column.
    Recovery is the first date the price gets back to the previous peak.
    """
    rows = {}
    for name, p in prices.dropna(how="all").items():
        p = p.dropna()
        trough = drawdown(p).idxmin()
        peak = p.loc[:trough].idxmax()
        recovered = p.loc[trough:][p.loc[trough:] >= p[peak]]
        recovery = recovered.index[0] if len(recovered) else pd.NaT
        rows[name] = {
            "Max drawdown": p[trough] / p[peak] - 1,
            "Peak": peak.date(),
            "Trough": trough.date(),
            "Recovery": recovery.date() if pd.notna(recovery) else None,
            "Months peak to trough": round((trough - peak).days / 30.44, 1),
            "Months trough to recovery": round((recovery - trough).days / 30.44, 1) if pd.notna(recovery) else np.nan,
        }
    return pd.DataFrame(rows).T


# ---------------------------------------------------------------------------
# Part 3: benchmark-relative metrics
# ---------------------------------------------------------------------------

def tracking_error(returns, benchmark, periods=12):
    """Annualized standard deviation of active returns (fund minus benchmark)."""
    active = returns - benchmark
    return active.std() * np.sqrt(periods)


def information_ratio(returns, benchmark, periods=12):
    """Annualized mean active return divided by tracking error."""
    active = returns - benchmark
    return active.mean() * periods / tracking_error(returns, benchmark, periods)


def capture_ratios(returns, benchmark, periods=12):
    """
    Up and down capture ratios (geometric, annualized).
    Up capture: fund return in months when the benchmark rose, as a share of the benchmark's.
    Down capture: the same for months when the benchmark fell. Below 1 is better.
    """
    up = benchmark > 0
    down = benchmark < 0
    return {
        "Up capture": cagr(returns[up], periods) / cagr(benchmark[up], periods),
        "Down capture": cagr(returns[down], periods) / cagr(benchmark[down], periods),
    }


def newey_west_lags(n_obs):
    """Rule-of-thumb number of lags for Newey-West standard errors."""
    return int(4 * (n_obs / 100) ** (2 / 9))


def capm_regression(returns, benchmark, rf, periods=12):
    """
    CAPM regression of fund excess returns on benchmark excess returns:
        (R_fund - Rf) = alpha + beta * (R_bench - Rf) + error
    Uses Newey-West (HAC) standard errors, robust to autocorrelation and heteroskedasticity.
    Returns the fitted statsmodels result and a dictionary of annualized statistics.
    """
    import statsmodels.api as sm

    y = (returns - rf).rename(f"{returns.name} excess return")
    X = sm.add_constant(benchmark - rf)
    X.columns = ["alpha", "beta"]
    model = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": newey_west_lags(len(y))})

    ci = model.conf_int(alpha=0.05)
    stats = {
        "Alpha (annual)": model.params["alpha"] * periods,
        "Alpha CI low": ci.loc["alpha", 0] * periods,
        "Alpha CI high": ci.loc["alpha", 1] * periods,
        "Alpha t-stat": model.tvalues["alpha"],
        "Alpha p-value": model.pvalues["alpha"],
        "Beta": model.params["beta"],
        "Beta t-stat vs 1": (model.params["beta"] - 1) / model.bse["beta"],
        "R-squared": model.rsquared,
    }
    return model, stats
