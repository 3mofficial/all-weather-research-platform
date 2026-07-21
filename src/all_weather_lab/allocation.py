"""Transparent risk-budgeted inverse-volatility allocation."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .config import ASSETS, ResearchConfig
from .quality import validate_returns


def _bounded_simplex(
    raw: np.ndarray,
    lower: float,
    upper: float,
    tolerance: float = 1e-12,
) -> np.ndarray:
    """Project positive scores onto a bounded unit simplex."""

    if np.any(raw <= 0) or not np.isfinite(raw).all():
        raise ValueError("allocation scores must be finite and positive")
    weights = raw / raw.sum()
    for _ in range(100):
        clipped = np.clip(weights, lower, upper)
        difference = 1.0 - clipped.sum()
        if abs(difference) <= tolerance:
            return clipped
        if difference > 0:
            free = clipped < upper - tolerance
            capacity = upper - clipped[free]
        else:
            free = clipped > lower + tolerance
            capacity = clipped[free] - lower
        if not free.any() or capacity.sum() <= tolerance:
            raise ValueError("weight bounds cannot satisfy the simplex")
        clipped[free] += difference * capacity / capacity.sum()
        weights = clipped
    raise RuntimeError("bounded simplex projection did not converge")


def risk_budget_weights(window: pd.DataFrame, config: ResearchConfig) -> pd.Series:
    """Allocate proportional to risk budget divided by trailing volatility."""

    if tuple(window.columns) != ASSETS:
        raise ValueError("window columns do not match the synthetic universe")
    volatility = window.std(ddof=1).to_numpy(dtype=float)
    if not np.isfinite(volatility).all() or np.any(volatility <= 0):
        raise ValueError("every asset needs positive finite trailing volatility")
    budgets = np.array([config.risk_budgets[asset] for asset in ASSETS], dtype=float)
    raw = budgets / volatility
    weights = _bounded_simplex(raw, config.min_weight, config.max_weight)
    return pd.Series(weights, index=ASSETS, name="weight")


def walk_forward_weights(returns: pd.DataFrame, config: ResearchConfig) -> pd.DataFrame:
    """Create causal weights using only observations strictly before each date."""

    validate_returns(returns, config)
    weights = pd.DataFrame(np.nan, index=returns.index, columns=ASSETS, dtype=float)
    current: pd.Series | None = None
    for position in range(config.lookback, len(returns)):
        if current is None or (position - config.lookback) % config.rebalance_every == 0:
            trailing = returns.iloc[position - config.lookback : position]
            current = risk_budget_weights(trailing, config)
        weights.iloc[position] = current.to_numpy()
    return weights.dropna(how="any")
