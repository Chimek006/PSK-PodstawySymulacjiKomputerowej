import unittest

import numpy as np

from psk_labs.poisson_process import generate_poisson_process, validate_poisson_process


class TestPoissonProcess(unittest.TestCase):
    def test_generated_process_has_expected_shape(self):
        interarrival_times, event_times = generate_poisson_process(count=100, lam=1.0, seed=42)

        self.assertEqual(len(interarrival_times), 100)
        self.assertEqual(len(event_times), 100)
        validate_poisson_process(interarrival_times, event_times, expected_count=100)

    def test_event_times_are_cumulative_sum(self):
        interarrival_times, event_times = generate_poisson_process(count=10, lam=2.0, seed=7)

        np.testing.assert_allclose(event_times, np.cumsum(interarrival_times))

    def test_invalid_parameters_raise_value_error(self):
        invalid_cases = [
            {"count": 0, "lam": 1.0},
            {"count": -1, "lam": 1.0},
            {"count": 10, "lam": 0.0},
            {"count": 10, "lam": -1.0},
        ]

        for params in invalid_cases:
            with self.subTest(params=params):
                with self.assertRaises(ValueError):
                    generate_poisson_process(**params)


if __name__ == "__main__":
    unittest.main()
