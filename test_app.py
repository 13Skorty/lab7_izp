import doctest
import unittest

from app import calculate_attendance_report


class TestAttendanceReport(unittest.TestCase):
    def test_basic_case(self):
        records = [
            {"name": "Іван", "date": "2026-04-01", "status": "present"},
            {"name": "Іван", "date": "2026-04-02", "status": "absent"},
            {"name": "Марія", "date": "2026-04-01", "status": "present"},
        ]

        expected = {
            "Іван": {"total": 2, "absences": 1, "attendance_percent": 50.0},
            "Марія": {"total": 1, "absences": 0, "attendance_percent": 100.0},
        }

        self.assertEqual(calculate_attendance_report(records), expected)

    def test_empty_list(self):
        self.assertEqual(calculate_attendance_report([]), {})

    def test_all_absent(self):
        records = [
            {"name": "Олег", "date": "2026-04-01", "status": "absent"},
            {"name": "Олег", "date": "2026-04-02", "status": "absent"},
        ]

        expected = {
            "Олег": {"total": 2, "absences": 2, "attendance_percent": 0.0}
        }

        self.assertEqual(calculate_attendance_report(records), expected)

    def test_doctests(self):
        import app
        result = doctest.testmod(app)
        self.assertEqual(result.failed, 0)


if __name__ == "__main__":
    unittest.main()
