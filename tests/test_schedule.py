import unittest
import csv
import os
import tempfile
from contextlib import redirect_stdout
from io import StringIO

from schedule_item import ScheduleItem
from schedule import Schedule


class TestSchedule(unittest.TestCase):

    def setUp(self):
        self.schedule = Schedule()

        self.course = ScheduleItem(
            subject="BIO",
            catalog="141",
            section="D01",
            component="DED",
            session="8W1",
            units=4,
            total_enrollment=19,
            capacity=30,
            instructor="Abrahams,Shaheem"
        )

        self.schedule.add_entry(self.course)

    def test_get_key(self):
        self.assertEqual(
            self.course.get_key(),
            ("BIO", "141", "D01")
        )

    def test_find_course(self):
        result = self.schedule.get_section("BIO", "141", "D01")
        self.assertEqual(result, self.course)

    def test_course_not_found(self):
        result = self.schedule.get_section("CSC", "999", "D01")
        self.assertIsNone(result)


    def test_subject_search(self):
        results = self.schedule.search(subject="BIO")
        self.assertEqual(results, [self.course])


    def test_subject_and_catalog(self):
        results = self.schedule.search(
            subject="BIO", catalog="141"
        )
        self.assertEqual(results, [self.course])

    def test_section_only(self):
        results = self.schedule.search(section="D01")
        self.assertEqual(results, [self.course])

    def test_instructor_search(self):
        results = self.schedule.search(instructor="abrahams")
        self.assertEqual(results, [self.course])

    def test_combined_search(self):
        results = self.schedule.search(
            subject="BIO",
            catalog="141",
            instructor="ABRAHAMS"
        )
        self.assertEqual(results, [self.course])


    def test_no_matches(self):
        results = self.schedule.search(subject="XYZ")
        self.assertEqual(results, [])

    def test_empty_search(self):
        with self.assertRaises(ValueError):
            self.schedule.search()


    def test_case_insensitive_key(self):
        result = self.schedule.get_section(
            " bio ", "141", "d01"
        )
        self.assertEqual(result, self.course)


    def test_duplicate_course(self):
        duplicate = self.schedule.add_entry(self.course)
        self.assertFalse(duplicate)
        self.assertEqual(
            len(self.schedule.get_all_entries()), 1
        )


    def test_course_values(self):
        self.assertEqual(self.course.units, 4)
        self.assertEqual(self.course.total_enrollment, 19)
        self.assertEqual(self.course.capacity, 30)

    
    def test_load_csv(self):
        schedule = Schedule()
        result = schedule.load_csv("courses.csv")
        self.assertTrue(result)
        self.assertGreater(len(schedule.get_all_entries()), 0)

    def test_missing_csv(self):
        schedule = Schedule()

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "missing.csv")

            with redirect_stdout(StringIO()):
                result = schedule.load_csv(path)

        self.assertFalse(result)

    def test_invalid_number(self):
        schedule = Schedule()

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "invalid.csv")

            with open(path, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Subject", "Catalog", "Section",
                    "Component", "Session", "Units",
                    "TotEnrl", "CapEnrl", "Instructor"
                ])
                writer.writerow([
                    "BIO", "141", "D01", "DED",
                    "8W1", "invalid", "19", "30",
                    "Abrahams,Shaheem"
                ])

            with redirect_stdout(StringIO()) as output:
                result = schedule.load_csv(path)

            self.assertTrue(result)
            self.assertEqual(len(schedule.get_all_entries()), 0)
            self.assertIn("Skipping row 2", output.getvalue())

    def test_missing_columns(self):
        schedule = Schedule()

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "missing_columns.csv")

            with open(path, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Subject", "Catalog"])
                writer.writerow(["BIO", "141"])

            with redirect_stdout(StringIO()):
                result = schedule.load_csv(path)

            self.assertFalse(result)



    def test_duplicate_csv_rows(self):
        schedule = Schedule()

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "duplicates.csv")

            with open(path, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Subject", "Catalog", "Section",
                    "Component", "Session", "Units",
                    "TotEnrl", "CapEnrl", "Instructor"
                ])

                row = [
                    "BIO", "141", "D01", "DED",
                    "8W1", "4", "19", "30",
                    "Abrahams,Shaheem"
                ]
                writer.writerow(row)
                writer.writerow(row)

            with redirect_stdout(StringIO()) as output:
                result = schedule.load_csv(path)

            self.assertTrue(result)
            self.assertEqual(len(schedule.get_all_entries()), 1)
            self.assertIn("Duplicate course skipped", output.getvalue())


if __name__ == "__main__":
    unittest.main()