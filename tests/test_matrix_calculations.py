import numbers
import unittest

import numpy as np

from psk_labs.matrix_calculations import (
    are_independent,
    calculate_all,
    correlation,
    covariance,
    marginal_distribution_x,
    marginal_distribution_y,
    validate_probability_matrix,
)


class TestCalculations(unittest.TestCase):
    def setUp(self):
        self.P = np.array(
            [
                [0.1, 0.2, 0.3],
                [0.1, 0.1, 0.2],
            ],
            dtype=float,
        )
        self.x_values = np.array([1, 2], dtype=float)
        self.y_values = np.array([3, 2, 1], dtype=float)

    def test_probability_matrix_sums_to_one(self):
        self.assertTrue(validate_probability_matrix(self.P))
        self.assertAlmostEqual(np.sum(self.P), 1.0)

    def test_marginal_distributions_sum_to_one(self):
        marginal_x = marginal_distribution_x(self.P)
        marginal_y = marginal_distribution_y(self.P)

        self.assertAlmostEqual(np.sum(marginal_x), 1.0)
        self.assertAlmostEqual(np.sum(marginal_y), 1.0)

    def test_covariance_and_correlation_are_numeric(self):
        cov_xy = covariance(self.x_values, self.y_values, self.P)
        rho = correlation(self.x_values, self.y_values, self.P)

        self.assertIsInstance(cov_xy, numbers.Real)
        self.assertIsInstance(rho, numbers.Real)

    def test_calculate_all_contains_expected_flags(self):
        results = calculate_all(self.x_values, self.y_values, self.P)

        self.assertFalse(results["independent"])
        self.assertFalse(results["linearly_dependent"])
        self.assertFalse(are_independent(self.P))


if __name__ == "__main__":
    unittest.main()
