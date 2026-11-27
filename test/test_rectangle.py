import unittest

from src import rectangle


class RectangleTestCase(unittest.TestCase):
    """Набор модульных тестов для функций модуля rectangle."""

    def test_zero_mul(self):
        """Проверяет площадь прямоугольника с нулевой стороной."""
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_square_mul(self):
        """Проверяет площадь прямоугольника с равными сторонами."""
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_positive(self):
        """Проверяет вычисление площади прямоугольника с разными целыми сторонами."""
        self.assertEqual(rectangle.area(4, 6), 24)

    def test_area_float(self):
        """Проверяет вычисление площади прямоугольника с дробными сторонами."""
        self.assertAlmostEqual(rectangle.area(2.5, 4.0), 10.0)

    def test_area_negative_raises(self):
        """Проверяет отклонение отрицательной стороны при расчёте площади."""
        with self.assertRaises(ValueError):
            rectangle.area(-4, 6)

    def test_area_invalid_type(self):
        """Проверяет обработку строкового аргумента при расчёте площади."""
        with self.assertRaises(TypeError):
            rectangle.area("a", 3)

    def test_perimeter_positive(self):
        """Проверяет вычисление периметра прямоугольника с положительными целыми сторонами."""
        self.assertEqual(rectangle.perimeter(4, 6), 20)

    def test_perimeter_zero(self):
        """Проверяет вычисление периметра вырожденного прямоугольника со сторонами 0."""
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_float(self):
        """Проверяет вычисление периметра прямоугольника с дробными сторонами."""
        self.assertAlmostEqual(rectangle.perimeter(2.5, 4.0), 13.0)

    def test_perimeter_negative_raises(self):
        """Проверяет отклонение отрицательной стороны при расчёте периметра."""
        with self.assertRaises(ValueError):
            rectangle.perimeter(-4, 6)

    def test_perimeter_invalid_type(self):
        """Проверяет обработку строковых аргументов при расчёте периметра."""
        with self.assertRaises(TypeError):
            rectangle.perimeter("4", "6")


if __name__ == "__main__":
    unittest.main()
