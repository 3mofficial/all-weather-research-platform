import unittest

from pandas.testing import assert_frame_equal

from all_weather_lab import ResearchConfig
from all_weather_lab.allocation import risk_budget_weights, walk_forward_weights
from all_weather_lab.data import generate_synthetic_returns


class AllocationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = ResearchConfig(lookback=60, rebalance_every=20)
        self.returns = generate_synthetic_returns(periods_per_regime=60, seed=11)

    def test_weights_respect_simplex_and_bounds(self) -> None:
        weights = risk_budget_weights(self.returns.iloc[:60], self.config)
        self.assertAlmostEqual(float(weights.sum()), 1.0, places=12)
        self.assertGreaterEqual(float(weights.min()), self.config.min_weight - 1e-12)
        self.assertLessEqual(float(weights.max()), self.config.max_weight + 1e-12)

    def test_future_changes_do_not_change_past_weights(self) -> None:
        baseline = walk_forward_weights(self.returns, self.config)
        changed = self.returns.copy()
        cutoff = changed.index[140]
        changed.loc[cutoff:] = changed.loc[cutoff:] * -3.0
        revised = walk_forward_weights(changed, self.config)
        assert_frame_equal(baseline.loc[:cutoff], revised.loc[:cutoff])

    def test_invalid_bounds_fail_early(self) -> None:
        with self.assertRaises(ValueError):
            ResearchConfig(min_weight=0.22, max_weight=0.35)


if __name__ == "__main__":
    unittest.main()
