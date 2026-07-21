"""Deterministic synthetic macro regimes; no market or employer data."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .config import ASSETS


REGIMES = (
    "growth_up",
    "inflation_up",
    "growth_down",
    "inflation_down",
)


def generate_synthetic_returns(
    periods_per_regime: int = 260,
    seed: int = 20260721,
    start: str = "2018-01-02",
) -> pd.DataFrame:
    """Generate public-demo returns from transparent factor loadings.

    The series is intentionally stylized. It tests engineering behavior across
    macro shocks and is not calibrated to any security, product, or backtest.
    """

    if periods_per_regime < 40:
        raise ValueError("periods_per_regime must be at least 40")

    rng = np.random.default_rng(seed)
    regime_sequence = np.repeat(REGIMES, periods_per_regime)
    total = len(regime_sequence)

    growth_mean = {
        "growth_up": 0.0008,
        "inflation_up": 0.0001,
        "growth_down": -0.0008,
        "inflation_down": -0.0001,
    }
    inflation_mean = {
        "growth_up": -0.0001,
        "inflation_up": 0.0008,
        "growth_down": 0.0001,
        "inflation_down": -0.0008,
    }

    growth = np.array([growth_mean[r] for r in regime_sequence])
    growth += rng.normal(0.0, 0.0060, total)
    inflation = np.array([inflation_mean[r] for r in regime_sequence])
    inflation += rng.normal(0.0, 0.0045, total)

    loadings = np.array(
        [
            [1.20, -0.25],
            [-0.70, -0.70],
            [-0.35, 0.65],
            [0.25, 1.10],
            [-0.15, 0.75],
        ]
    )
    carry = np.array([0.00016, 0.00008, 0.00007, 0.00006, 0.00005])
    idiosyncratic_vol = np.array([0.0070, 0.0040, 0.0045, 0.0080, 0.0060])

    factors = np.column_stack([growth, inflation])
    returns = factors @ loadings.T + carry
    returns += rng.normal(0.0, idiosyncratic_vol, size=(total, len(ASSETS)))

    index = pd.bdate_range(start=start, periods=total)
    frame = pd.DataFrame(returns, index=index, columns=ASSETS)
    frame.index.name = "date"
    frame.attrs["source"] = "deterministic synthetic macro-factor generator"
    frame.attrs["seed"] = seed
    return frame
