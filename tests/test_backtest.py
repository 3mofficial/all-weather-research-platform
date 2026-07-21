import unittest

from all_weather_lab import ResearchConfig
from all_weather_lab.backtest import run_backtest
from all_weather_lab.data import generate_synthetic_returns


class BacktestTests(unittest.TestCase):
    def setUp(self) -> None:
        self.returns = generate_synthetic_returns(periods_per_regime=60, seed=19)

    def test_costs_reduce_terminal_equity(self) -> None:
        free = run_backtest(
            self.returns,
            ResearchConfig(lookback=60, rebalance_every=20, turnover_cost_bps=0),
        )
        costly = run_backtest(
            self.returns,
            ResearchConfig(lookback=60, rebalance_every=20, turnover_cost_bps=25),
        )
        self.assertLess(float(costly.daily["equity"].iloc[-1]), float(free.daily["equity"].iloc[-1]))

    def test_summary_is_explicitly_synthetic(self) -> None:
        result = run_backtest(self.returns, ResearchConfig(lookback=60))
        self.assertEqual(result.summary["data_source"], "synthetic_only")
        self.assertEqual(result.summary["observations"], len(self.returns) - 60)
        self.assertIn("max_drawdown", result.summary)


if __name__ == "__main__":
    unittest.main()
