"""White-box all-weather research components for synthetic demonstrations."""

from .allocation import risk_budget_weights, walk_forward_weights
from .backtest import BacktestResult, run_backtest
from .config import ASSETS, ResearchConfig
from .data import generate_synthetic_returns
from .quality import DataQualityError, validate_returns

__all__ = [
    "ASSETS",
    "BacktestResult",
    "DataQualityError",
    "ResearchConfig",
    "generate_synthetic_returns",
    "risk_budget_weights",
    "run_backtest",
    "validate_returns",
    "walk_forward_weights",
]
