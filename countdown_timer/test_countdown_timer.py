"""Tests for countdown_timer."""
import unittest
from datetime import datetime, timezone
import countdown_timer as ct


class CountdownTests(unittest.TestCase):
    def test_breakdown(self):
        self.assertEqual(ct.breakdown(90061), {"days": 1, "hours": 1, "minutes": 1, "seconds": 1})

    def test_future_and_past(self):
        now = datetime(2026, 1, 1, tzinfo=timezone.utc)
        parts, future = ct.countdown(datetime(2026, 1, 3, tzinfo=timezone.utc), now)
        self.assertTrue(future)
        self.assertEqual(parts["days"], 2)
        _, future = ct.countdown(datetime(2025, 1, 1, tzinfo=timezone.utc), now)
        self.assertFalse(future)


if __name__ == "__main__":
    unittest.main()
