"""Tests for schedule_planner."""
import unittest
import schedule_planner as sp


class SchedulePlannerTests(unittest.TestCase):
    def test_free_slots(self):
        busy = sp.parse_busy("09:00-10:00,13:00-14:00")
        self.assertEqual(sp.free_slots(busy, "09:00", "15:00", 30),
                         [("10:00", "10:30"), ("14:00", "14:30")])

    def test_no_slots(self):
        self.assertEqual(sp.free_slots([(0, 600)], "00:00", "10:00", 30), [])


if __name__ == "__main__":
    unittest.main()
