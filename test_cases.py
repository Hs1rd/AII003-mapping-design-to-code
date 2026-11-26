""" To run the tests, put the files in the same folder and run 
             (python -m unittest test_cases.py -v)
"""

import unittest
from student import Student


class TestStudent(unittest.TestCase):

    def setUp(self):
        self.student = Student(1, "Charlie Chaplin", 20, "Software Engineering")

    def test_tc01_create_valid_student(self):
        self.assertEqual(self.student.student_id, 1)
        self.assertEqual(self.student.name, "Charlie Chaplin")
        self.assertEqual(self.student.age, 20)
        self.assertEqual(self.student.major, "Software Engineering")
        self.assertEqual(self.student.grades, {})

    def test_tc02_empty_name_rejected(self):
        with self.assertRaises(ValueError):
            Student(1, "", 20, "SE")

    def test_tc03_negative_age_rejected(self):
        with self.assertRaises(ValueError):
            Student(1, "Ayse", -5, "SE")

    def test_tc04_invalid_id_rejected(self):
        with self.assertRaises(ValueError):
            Student(0, "Ayse", 20, "SE")

    def test_tc05_add_valid_grade(self):
        self.student.add_grade("Math", 80)
        self.assertEqual(self.student.get_grade("Math"), 80)

    def test_tc06_grade_above_100_rejected(self):
        with self.assertRaises(ValueError):
            self.student.add_grade("Math", 101)

    def test_tc07_negative_grade_rejected(self):
        with self.assertRaises(ValueError):
            self.student.add_grade("Math", -1)

    def test_tc08_average_no_grades(self):
        self.assertEqual(self.student.get_average(), 0.0)

    def test_tc09_average_multiple_grades(self):
        self.student.add_grade("Math", 80)
        self.student.add_grade("Physics", 60)
        self.assertEqual(self.student.get_average(), 70.0)

    def test_tc10_passing_boundary(self):
        self.student.add_grade("Math", 50)
        self.assertTrue(self.student.is_passing())

    def test_tc11_failing_student(self):
        self.student.add_grade("Math", 49)
        self.assertFalse(self.student.is_passing())

    def test_tc12_missing_course_returns_none(self):
        self.assertIsNone(self.student.get_grade("Unknown"))

    def test_tc13_update_grade_overwrites(self):
        self.student.add_grade("Math", 60)
        self.student.add_grade("Math", 90)
        self.assertEqual(self.student.get_grade("Math"), 90)

    def test_tc14_get_info_contains_details(self):
        info = self.student.get_info()
        self.assertIn("Charlie Chaplin", info)
        self.assertIn("1", info)


if __name__ == "__main__":
    unittest.main()


