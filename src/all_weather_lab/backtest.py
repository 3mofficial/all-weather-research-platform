"""Causal portfolio accounting with explicit turnover costs."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .allocation import walk_forward_weights
from .config import ResearchConfig


@dataclass(frozen=True)
class BacktestResult:
    weights: pd.DataFrame
    daily: pd.DataFrame
    summary: dict[str, float | int | str]


def _max_drawdown(equity: pd.Series) -> float:
    drawdown = equity / equity.cummax() - 1.0
    return float(drawdown.min())


def run_backtest(returns: pd.DataFrame, config: ResearchConfig) -> BacktestResult:
    """Run a research-only backtest on weights known before each live return."""

    weights = walk_forward_weights(returns, config)
    live_returns = returns.loc[weights.index]
    gross = (weights * live_returns).sum(axis=1)

    turnover = weights.diff().abs().sum(axis=1)
    turnover.iloc[0] = float(weights.iloc[0].abs().sum())
    cost = turnover * config.turnover_cost_bps / 10_000.0
    net = gross - cost
    equity = (1.0 + net).cumprod()

    observations = len(net)
    years = observations / config.annualization
    annualized_return = float(equity.iloc[-1] ** (1.0 / years) - 1.0)
    annualized_volatility = float(net.std(ddof=1) * np.sqrt(config.annualization))
    sharpe = (
        float(net.mean() / net.std(ddof=1) * np.sqrt(config.annualization))
        if net.std(ddof=1) > 0
        else 0.0
    )

    daily = pd.DataFrame(
        {
            "gross_return": gross,
            "turnover": turnover,
            "cost": cost,
            "net_return": net,
            "equity": equity,
        }
    )
    summary: dict[str, float | int | str] = {
        "data_source": "synthetic_only",
        "observations": observations,
        "annualized_return": annualized_return,
        "annualized_volatility": annualized_volatility,
        "sharpe_zero_rate": sharpe,
        "max_drawdown": _max_drawdown(equity),
        "average_daily_turnover": float(turnover.mean()),
        "total_cost": float(cost.sum()),
    }
    return BacktestResult(weights=weights, daily=daily, summary=summary)
