import unittest

from src import square


class SquareTestCase(unittest.TestCase):
    """Набор модульных тестов для функций модуля square."""

    def test_area_positive(self):
        """Проверяет вычисление площади квадрата при положительной целой стороне."""
        self.assertEqual(square.area(5), 25)

    def test_area_zero(self):
        """Проверяет вычисление площади квадрата при нулевой стороне."""
        self.assertEqual(square.area(0), 0)

    def test_area_float(self):
        """Проверяет вычисление площади квадрата при дробной стороне."""
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_area_negative_raises(self):
        """Проверяет отклонение отрицательной стороны при расчёте площади."""
        with self.assertRaises(ValueError):
            square.area(-5)

    def test_area_invalid_type(self):
        """Проверяет обработку строкового аргумента при расчёте площади."""
        with self.assertRaises(TypeError):
            square.area("5")

    def test_perimeter_positive(self):
        """Проверяет вычисление периметра квадрата при положительной целой стороне."""
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_zero(self):
        """Проверяет вычисление периметра квадрата при нулевой стороне."""
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_float(self):
        """Проверяет вычисление периметра квадрата при дробной стороне."""
        self.assertAlmostEqual(square.perimeter(2.5), 10.0)

    def test_perimeter_negative_raises(self):
        """Проверяет отклонение отрицательной стороны при расчёте периметра."""
        with self.assertRaises(ValueError):
            square.perimeter(-5)

    def test_perimeter_invalid_type(self):
        """Проверяет обработку строкового аргумента при расчёте периметра."""
        with self.assertRaises(TypeError):
            square.perimeter("5")


if __name__ == "__main__":
    unittest.main()
