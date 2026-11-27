import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertAlmostEqual(circle.area(5), math.pi * 25)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(2.5), math.pi * 6.25)

    def test_area_large(self):
        self.assertAlmostEqual(circle.area(1000), math.pi * 1_000_000)

    def test_perimeter_positive(self):
        self.assertAlmostEqual(circle.perimeter(5), 2 * math.pi * 5)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_string(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area("5")


class RectangleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(rectangle.area(10, 5), 50)

    def test_area_square(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(rectangle.area(0.1, 0.2), 0.02)

    def test_area_large(self):
        self.assertEqual(rectangle.area(100_000, 200_000), 20_000_000_000)

    def test_perimeter_positive(self):
        self.assertEqual(rectangle.perimeter(10, 5), 30)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(-10, 5)

    def test_area_string(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area("5", 2)


class SquareTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(square.area(6), 36)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_area_large(self):
        self.assertEqual(square.area(10000), 100_000_000)

    def test_perimeter_positive(self):
        self.assertEqual(square.perimeter(6), 24)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-6)

    def test_perimeter_string(self):
        with self.assertRaises((TypeError, ValueError)):
            square.perimeter("5")


class TriangleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(triangle.area(10, 5), 25)

    def test_area_zero(self):
        self.assertEqual(triangle.area(10, 0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(3.5, 4), 7.0)

    def test_perimeter_positive(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_float(self):
        self.assertAlmostEqual(triangle.perimeter(2.5, 3.5, 4.0), 10.0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_perimeter_invalid_triangle(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)

    def test_perimeter_string(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.perimeter("3", "4", "5")


if __name__ == "__main__":
    unittest.main()