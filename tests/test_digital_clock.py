import sys
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from digital_clock import date_text, milliseconds_to_next_second, time_parts  # noqa: E402


class ClockTests(unittest.TestCase):
    def values(self, hour, use_24h=False):
        return [v for _label, v in time_parts(datetime(2026, 1, 5, hour, 7, 9), use_24h)]

    def test_twelve_hour_edges(self):
        self.assertEqual(self.values(0), ["12", "07", "09", "AM"])
        self.assertEqual(self.values(12), ["12", "07", "09", "PM"])
        self.assertEqual(self.values(23), ["11", "07", "09", "PM"])

    def test_twenty_four_hour(self):
        self.assertEqual(self.values(0, True), ["00", "07", "09"])
        self.assertEqual(self.values(23, True), ["23", "07", "09"])

    def test_date_has_no_leading_zero(self):
        self.assertIn(" 5 ", date_text(datetime(2026, 1, 5)))

    def test_next_tick_lands_after_the_second(self):
        self.assertEqual(milliseconds_to_next_second(datetime(2026, 1, 1, 0, 0, 0, 250_000)), 755)


if __name__ == "__main__":
    unittest.main()
