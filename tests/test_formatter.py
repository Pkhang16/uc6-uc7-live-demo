"""Unit tests for the toy formatter module."""

import unittest

from formatter import format_amount, parse_positive_amount


class TestFormatter(unittest.TestCase):
    def test_format_amount_includes_currency_prefix(self) -> None:
        self.assertTrue(format_amount(10, "EUR").startswith("EUR "))
        self.assertTrue(format_amount(5).startswith("USD "))

    def test_format_amount_rejects_non_numeric(self) -> None:
        with self.assertRaises(TypeError):
            format_amount("12.34")  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            format_amount(True)  # type: ignore[arg-type]

    def test_parse_positive_amount_valid(self) -> None:
        self.assertEqual(parse_positive_amount(" 42.50 "), 42.5)
        self.assertEqual(parse_positive_amount("0"), 0.0)

    def test_parse_positive_amount_rejects_negative(self) -> None:
        with self.assertRaises(ValueError):
            parse_positive_amount("-1.00")


if __name__ == "__main__":
    unittest.main()
