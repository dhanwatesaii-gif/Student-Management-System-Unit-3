import unittest
from validation import calculate_average, calculate_grade, attendance_percentage, number

class ValidationTests(unittest.TestCase):
    def test_grade_boundaries(self):
        for value, grade in [(0,'F'), (39.99,'F'), (40,'E'), (50,'D'), (60,'C'),
                             (70,'B'), (80,'A'), (90,'A+'), (100,'A+')]:
            self.assertEqual(calculate_grade(value), grade)
    def test_invalid_marks(self):
        for value in (-1,101,float('nan'),float('inf'),True,'90'):
            with self.assertRaises(ValueError): number(value, 'mark')
    def test_average(self):
        self.assertEqual(calculate_average([60,80,100]),80)
        with self.assertRaises(ValueError): calculate_average([])
    def test_attendance_boundaries(self):
        self.assertEqual(attendance_percentage(0,10),0)
        self.assertEqual(attendance_percentage(10,10),100)
        self.assertIsNone(attendance_percentage(0,0))
        for args in [(11,10),(-1,10),(1.5,10),(True,10)]:
            with self.assertRaises(ValueError): attendance_percentage(*args)
