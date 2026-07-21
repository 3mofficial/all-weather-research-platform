import unittest

import numpy as np
import pandas as pd
from pandas.testing import assert_frame_equal

from all_weather_lab import DataQualityError, ResearchConfig
from all_weather_lab.data import generate_synthetic_returns
from all_weather_lab.quality import validate_returns


class SyntheticDataTests(unittest.TestCase):
    def test_generator_is_deterministic(self) -> None:
        left = generate_synthetic_returns(periods_per_regime=50, seed=7)
        right = generate_synthetic_returns(periods_per_regime=50, seed=7)
        assert_frame_equal(left, right)

    def test_quality_gate_rejects_missing_value(self) -> None:
        returns = generate_synthetic_returns(periods_per_regime=50)
        returns.iloc[10, 2] = np.nan
        with self.assertRaises(DataQualityError):
            validate_returns(returns, ResearchConfig(lookback=40))

    def test_quality_gate_rejects_duplicate_date(self) -> None:
        returns = generate_synthetic_returns(periods_per_regime=50)
        duplicate = pd.concat([returns.iloc[:2], returns.iloc[1:]])
        with self.assertRaises(DataQualityError):
            validate_returns(duplicate, ResearchConfig(lookback=40))


if __name__ == "__main__":
    unittest.main()
