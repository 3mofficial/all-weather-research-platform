"""Explicit configuration and invariants for the public demonstration."""

from __future__ import annotations

from dataclasses import dataclass, field


ASSETS = (
    "growth_asset",
    "nominal_bond",
    "inflation_bond",
    "commodity_basket",
    "defensive_metal",
)


@dataclass(frozen=True)
class ResearchConfig:
    """Small, explicit configuration for a causal walk-forward experiment."""

    lookback: int = 126
    rebalance_every: int = 21
    annualization: int = 252
    min_weight: float = 0.05
    max_weight: float = 0.35
    turnover_cost_bps: float = 5.0
    max_abs_daily_return: float = 0.25
    risk_budgets: dict[str, float] = field(
        default_factory=lambda: {asset: 1.0 / len(ASSETS) for asset in ASSETS}
    )

    def __post_init__(self) -> None:
        if self.lookback < 20:
            raise ValueError("lookback must be at least 20 observations")
        if self.rebalance_every < 1:
            raise ValueError("rebalance_every must be positive")
        if self.annualization < 1:
            raise ValueError("annualization must be positive")
        if not 0 <= self.min_weight <= self.max_weight <= 1:
            raise ValueError("weight bounds must satisfy 0 <= min <= max <= 1")
        if self.min_weight * len(ASSETS) > 1 + 1e-12:
            raise ValueError("minimum weights make the simplex infeasible")
        if self.max_weight * len(ASSETS) < 1 - 1e-12:
            raise ValueError("maximum weights make the simplex infeasible")
        if self.turnover_cost_bps < 0:
            raise ValueError("turnover cost cannot be negative")
        if self.max_abs_daily_return <= 0:
            raise ValueError("daily return limit must be positive")
        if set(self.risk_budgets) != set(ASSETS):
            raise ValueError("risk_budgets must cover the exact synthetic universe")
        if any(value <= 0 for value in self.risk_budgets.values()):
            raise ValueError("risk budgets must be strictly positive")
