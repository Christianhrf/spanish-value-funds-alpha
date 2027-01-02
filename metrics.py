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
