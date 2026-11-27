import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    """Набор unit-тестов для проверки функций модуля circle (площадь и длина окружности)."""
    def test_area_positive(self):
        self.assertAlmostEqual(circle.area(5), math.pi * 25)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(2.5), math.pi * 6.25)

    def test_perimeter_positive(self):
        self.assertAlmostEqual(circle.perimeter(5), 2 * math.pi * 5)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)
    def test_area_negative(self):
        # Негативный тест: радиус не может быть отрицательным
        with self.assertRaises(ValueError):
            circle.area(-5)


class RectangleTestCase(unittest.TestCase):
    """Набор unit-тестов для проверки функций модуля rectangle (площадь и периметр прямоугольника)."""
    def test_area_positive(self):
        self.assertEqual(rectangle.area(10, 5), 50)

    def test_area_square(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_perimeter_positive(self):
        self.assertEqual(rectangle.perimeter(10, 5), 30)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)
    def test_area_negative(self):
        # Негативный тест: длина стороны не может быть отрицательной
        with self.assertRaises(ValueError):
            rectangle.area(-10, 5)


class SquareTestCase(unittest.TestCase):
    """Набор unit-тестов для проверки функций модуля square (площадь и периметр квадрата)."""
    def test_area_positive(self):
        self.assertEqual(square.area(6), 36)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_perimeter_positive(self):
        self.assertEqual(square.perimeter(6), 24)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)
    def test_area_negative(self):
        # Негативный тест: сторона квадрата не может быть отрицательной
        with self.assertRaises(ValueError):
            square.area(-6)


class TriangleTestCase(unittest.TestCase):
    """Набор unit-тестов для проверки функций модуля triangle (площадь и периметр треугольника)."""
    def test_area_positive(self):
        self.assertEqual(triangle.area(10, 5), 25)

    def test_area_zero(self):
        self.assertEqual(triangle.area(10, 0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(3.5, 4), 7.0)

    def test_perimeter_positive(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_zero(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)
    def test_perimeter_negative(self):
        # Негативный тест: стороны треугольника не могут быть отрицательными
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)


if __name__ == "__main__":
    unittest.main()