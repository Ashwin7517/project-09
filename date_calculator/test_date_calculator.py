"""Tests for date_calculator."""
import unittest
import date_calculator as dc


class DateCalculatorTests(unittest.TestCase):
    def test_add_days(self):
        self.assertEqual(dc.add_days("2026-12-22", 10), "2027-01-01")
        self.assertEqual(dc.add_days("2024-02-28", 1), "2024-02-29")

    def test_days_between(self):
        self.assertEqual(dc.days_between("2026-01-01", "2026-01-31"), 30)
        self.assertEqual(dc.days_between("2026-01-01", "2025-12-31"), -1)


if __name__ == "__main__":
    unittest.main()
