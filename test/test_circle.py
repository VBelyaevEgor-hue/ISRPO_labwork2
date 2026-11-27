import math
import unittest

from src import circle


class CircleTestCase(unittest.TestCase):
    """Набор модульных тестов для функций модуля circle."""

    def test_area_positive(self):
        """Проверяет вычисление площади круга при положительном целом радиусе."""
        self.assertAlmostEqual(circle.area(5), 3.141592653589793 * 25)

    def test_area_zero(self):
        """Проверяет вычисление площади круга при нулевом радиусе."""
        self.assertEqual(circle.area(0), 0)

    def test_area_float(self):
        """Проверяет вычисление площади круга при дробном радиусе."""
        self.assertAlmostEqual(circle.area(2.5), 3.141592653589793 * 6.25)

    def test_area_negative_raises(self):
        """Проверяет отклонение отрицательного радиуса при расчёте площади."""
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_invalid_type(self):
        """Проверяет обработку некорректного типа аргумента при расчёте площади."""
        with self.assertRaises(TypeError):
            circle.area("5")

    def test_perimeter_positive(self):
        """Проверяет вычисление длины окружности при положительном целом радиусе."""
        self.assertAlmostEqual(circle.perimeter(5), 2 * 3.141592653589793 * 5)

    def test_perimeter_zero(self):
        """Проверяет вычисление длины окружности при нулевом радиусе."""
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_float(self):
        """Проверяет вычисление длины окружности при дробном радиусе."""
        self.assertAlmostEqual(circle.perimeter(2.5), 2 * 3.141592653589793 * 2.5)

    def test_perimeter_negative_raises(self):
        """Проверяет отклонение отрицательного радиуса при расчёте периметра."""
        with self.assertRaises(ValueError):
            circle.perimeter(-5)

    def test_perimeter_invalid_type(self):
        """Проверяет обработку некорректного типа аргумента при расчёте периметра."""
        with self.assertRaises(TypeError):
            circle.perimeter("5")


if __name__ == "__main__":
    unittest.main()
