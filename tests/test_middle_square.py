import unittest

from psk_labs.middle_square import (
    detect_cycle,
    generate_middle_square_sequence,
    middle_square_method,
    normalize_value,
)


class TestMiddleSquare(unittest.TestCase):
    def test_number_of_generated_values_is_correct(self):
        values = middle_square_method(1234, 10)

        self.assertEqual(len(values), 10)

    def test_generated_values_are_in_range(self):
        values = middle_square_method(1234, 50)

        self.assertTrue(all(0 <= value <= 1 for value in values))

    def test_seed_1234_generates_repeatable_values(self):
        values = middle_square_method(1234, 5)

        self.assertEqual(values, [0.5227, 0.3215, 0.3362, 0.3030, 0.1809])

    def test_detect_cycle_finds_repeated_seed(self):
        seed_sequence = [1234, 5227, 3215, 3362, 5227]

        self.assertEqual(detect_cycle(seed_sequence), (1, 4, 5227))

    def test_detect_cycle_returns_none_without_repetition(self):
        seed_sequence = [1234, 5227, 3215, 3362]

        self.assertIsNone(detect_cycle(seed_sequence))

    def test_invalid_input_data_raises_value_error(self):
        invalid_cases = [
            (0, 10),
            (-1234, 10),
            (1234, 0),
            (1234, -5),
            ("1234", 10),
            (1234, "10"),
        ]

        for seed, n_samples in invalid_cases:
            with self.subTest(seed=seed, n_samples=n_samples):
                with self.assertRaises(ValueError):
                    generate_middle_square_sequence(seed, n_samples)

    def test_normalize_value(self):
        self.assertEqual(normalize_value(5227, 4), 0.5227)


if __name__ == "__main__":
    unittest.main()
