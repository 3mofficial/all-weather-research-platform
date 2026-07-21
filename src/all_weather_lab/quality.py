"""Fail-closed data contracts for the synthetic research pipeline."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .config import ASSETS, ResearchConfig


class DataQualityError(ValueError):
    """Raised when research inputs violate an explicit data contract."""


def validate_returns(returns: pd.DataFrame, config: ResearchConfig) -> None:
    """Validate the full input before any allocation or performance output."""

    if not isinstance(returns, pd.DataFrame):
        raise DataQualityError("returns must be a pandas DataFrame")
    if tuple(returns.columns) != ASSETS:
        raise DataQualityError("columns must match the exact synthetic universe")
    if not isinstance(returns.index, pd.DatetimeIndex):
        raise DataQualityError("index must be a DatetimeIndex")
    if not returns.index.is_monotonic_increasing:
        raise DataQualityError("dates must be sorted ascending")
    if returns.index.has_duplicates:
        raise DataQualityError("duplicate dates are not allowed")
    if len(returns) <= config.lookback:
        raise DataQualityError("insufficient history for one live observation")
    values = returns.to_numpy(dtype=float)
    if not np.isfinite(values).all():
        raise DataQualityError("missing or non-finite returns are not allowed")
    if np.abs(values).max() > config.max_abs_daily_return:
        raise DataQualityError("daily return exceeds the configured integrity limit")
