import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from diagnostic_urgency import (
    UrgencyComponents,
    aggregate_score,
    expected_severity,
    preventable_severity_benefit,
    time_sensitivity,
)


class ScoringTests(unittest.TestCase):
    def test_expected_severity_is_probability_weighted(self) -> None:
        self.assertAlmostEqual(expected_severity((0.5, 0.5), (2, 6)), 4.0)

    def test_preventable_benefit_cannot_be_negative(self) -> None:
        self.assertEqual(
            preventable_severity_benefit((0.8, 0.2), (0.2, 0.8), (1, 5)),
            0.0,
        )

    def test_time_sensitivity_decreases_with_horizon(self) -> None:
        self.assertEqual(time_sensitivity(0), 1.0)
        self.assertAlmostEqual(time_sensitivity(4), 0.2)

    def test_invalid_probability_total_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            expected_severity((0.7, 0.7), (1, 2))

    def test_equal_weight_aggregation_uses_reference_maxima(self) -> None:
        components = UrgencyComponents(2.0, 4.0, 6.0, 1.0)
        self.assertAlmostEqual(
            aggregate_score(components, reference_maxima=(2.0, 4.0, 6.0, 1.0)),
            1.0,
        )


if __name__ == "__main__":
    unittest.main()
