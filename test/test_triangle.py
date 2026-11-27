import unittest

from src import triangle


class TriangleTestCase(unittest.TestCase):
    """Набор модульных тестов для функций модуля triangle."""

    def test_area_positive(self):
        """Проверяет вычисление площади треугольника по основанию и высоте."""
        self.assertEqual(triangle.area(6, 4), 12.0)

    def test_area_zero(self):
        """Проверяет вычисление площади треугольника при нулевом основании."""
        self.assertEqual(triangle.area(0, 4), 0)

    def test_area_float(self):
        """Проверяет вычисление площади треугольника при дробных параметрах."""
        self.assertAlmostEqual(triangle.area(3.5, 2.0), 3.5)

    def test_area_negative_raises(self):
        """Проверяет отклонение отрицательного основания при расчёте площади."""
        with self.assertRaises(ValueError):
            triangle.area(-6, 4)

    def test_area_invalid_type(self):
        """Проверяет обработку строкового аргумента при расчёте площади."""
        with self.assertRaises(TypeError):
            triangle.area("6", 4)

    def test_perimeter_positive(self):
        """Проверяет вычисление периметра треугольника с корректными целыми сторонами."""
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_zero(self):
        """Проверяет вычисление периметра вырожденного треугольника со сторонами 0."""
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_perimeter_float(self):
        """Проверяет вычисление периметра треугольника с дробными сторонами."""
        self.assertAlmostEqual(triangle.perimeter(2.5, 3.5, 4.0), 10.0)

    def test_perimeter_invalid_triangle_raises(self):
        """Проверяет отклонение сторон, нарушающих неравенство треугольника."""
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)

    def test_perimeter_negative_raises(self):
        """Проверяет отклонение отрицательной стороны при расчёте периметра."""
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_perimeter_invalid_type(self):
        """Проверяет обработку строковых аргументов при расчёте периметра."""
        with self.assertRaises(TypeError):
            triangle.perimeter("3", "4", "5")


if __name__ == "__main__":
    unittest.main()
