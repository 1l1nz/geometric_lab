import unittest
import circle
import rectangle
import square
import triangle


circle_area = 50.26548245743669
circle_area_float = 7.0685834705770345
big_radius = 1000
big_circle_area = 3141592.653589793
circle_perim = 25.132741228718345

big_side_a = 100000
big_side_b = 200000
big_rect_area = 20000000000

big_square_side = 10000
big_square_area = 100000000


class CircleTestCase(unittest.TestCase):
    def test_area_normal(self):
        self.assertAlmostEqual(circle.area(4), circle_area)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)

    def test_float_radius(self):
        self.assertAlmostEqual(circle.area(1.5), circle_area_float)

    def test_big_radius(self):
        self.assertAlmostEqual(circle.area(big_radius), big_circle_area)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(4), circle_perim)

    def test_negative_radius(self):
        with self.assertRaises(ValueError):
            circle.area(-3)

    def test_str_radius(self):
        with self.assertRaises(TypeError):
            circle.area("abc")


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(4, 7), 28)

    def test_equal_sides(self):
        self.assertEqual(rectangle.area(5, 5), 25)

    def test_zero_side(self):
        self.assertEqual(rectangle.area(8, 0), 0)

    def test_float_sides(self):
        self.assertAlmostEqual(rectangle.area(1.5, 2.5), 3.75)

    def test_big_sides(self):
        self.assertEqual(rectangle.area(big_side_a, big_side_b), big_rect_area)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(4, 7), 22)

    def test_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle.area(-4, 7)

    def test_str_side(self):
        with self.assertRaises(TypeError):
            rectangle.area("4", 3)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)

    def test_float_side(self):
        self.assertAlmostEqual(square.area(1.5), 2.25)

    def test_big_side(self):
        self.assertEqual(square.area(big_square_side), big_square_area)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_negative_side(self):
        with self.assertRaises(ValueError):
            square.area(-5)

    def test_str_perimeter(self):
        with self.assertRaises(TypeError):
            square.perimeter("5")


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_zero_height(self):
        self.assertEqual(triangle.area(6, 0), 0)

    def test_float_area(self):
        self.assertAlmostEqual(triangle.area(2.5, 4), 5.0)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_float_perimeter(self):
        self.assertAlmostEqual(triangle.perimeter(1.5, 2.5, 3.0), 7.0)

    def test_negative_side(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_not_a_triangle(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(2, 3, 10)

    def test_str_sides(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("3", "4", "5")


if __name__ == '__main__':
    unittest.main()