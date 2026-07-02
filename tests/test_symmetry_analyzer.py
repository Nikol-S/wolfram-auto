"""
Модуль тестирования анализа симметрии.
"""
import sys
import os
# Добавляем корень проекта в пути поиска, чтобы тест видел папку utils
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from utils.symmetry_analyzer import (
    calculate_row_symmetry, #симетрия строки
    analyze_symmetry, #симметрию диаграммы относительно вертикальной оси
    get_symmetry_statistics, #Получает полную статистику симметрии диаграммы
    find_most_symmetric_row, #макс симетрия
    find_least_symmetric_row #мин симетрия
)


class TestSymmetryAnalyzer(unittest.TestCase):
    """Тесты для модуля анализа симметрии."""

    def test_calculate_row_symmetry_perfect(self):
        """Проверка вычисления симметрии для идеально симметричных строк."""
        # Идеально симметричная строка (четная длина)
        row = [1, 0, 0, 1]
        self.assertEqual(calculate_row_symmetry(row), 1.0)

        # Идеально симметричная строка (нечетная длина)
        row = [1, 0, 1, 0, 1]
        self.assertEqual(calculate_row_symmetry(row), 1.0)

        # Строка из одной клетки
        row = [1]
        self.assertEqual(calculate_row_symmetry(row), 1.0)

        # Строка из одинаковых клеток
        row = [1, 1, 1, 1]
        self.assertEqual(calculate_row_symmetry(row), 1.0)

    def test_calculate_row_symmetry_asymmetric(self):
        """Проверка вычисления симметрии для асимметричных строк."""
        # Полностью асимметричная строка
        row = [1, 0, 1, 0]
        # Сравниваем: (1,0) и (0,1) -> 2 несовпадения из 2
        self.assertEqual(calculate_row_symmetry(row), 0.0)

        # Полностью асимметричная строка
        row = [1, 1, 0, 0]
        # Сравниваем: (1,0) -> не совпадают, (0,1) -> не совпадают
        self.assertEqual(calculate_row_symmetry(row), 0.0)

    def test_calculate_row_symmetry_partial(self):
        """Проверка вычисления симметрии для частично симметричных строк."""
        row = [1, 0, 1, 1]
        # Сравниваем: (1,1) -> совпадают, (0,1) -> не совпадают
        self.assertEqual(calculate_row_symmetry(row), 0.5)

        row = [0, 1, 1, 0, 0]
        # Сравниваем: (0,0) -> совпадают, (1,0) -> не совпадают
        self.assertEqual(calculate_row_symmetry(row), 0.5)

    def test_analyze_symmetry(self):
        """Проверка анализа симметрии всей диаграммы."""
        diagram = [
            [1, 0, 0, 1],  # симметрия 1.0
            [1, 0, 1, 0],  # симметрия 0.0
            [1, 1, 1, 1],  # симметрия 1.0
        ]

        coefficients, global_symmetry = analyze_symmetry(diagram)

        self.assertEqual(coefficients, [1.0, 0.0, 1.0])
        self.assertAlmostEqual(global_symmetry, 2.0/3.0)

    def test_find_most_symmetric_row(self):
        """Проверка поиска наиболее симметричной строки."""
        diagram = [
            [1, 0, 0, 1],  # 1.0
            [1, 0, 1, 0],  # 0.0
            [1, 1, 0, 1],  # 0.5
            [0, 0, 0, 0],  # 1.0
        ]

        idx, coeff = find_most_symmetric_row(diagram)
        self.assertEqual(idx, 0)  # Первая строка с симметрией 1.0
        self.assertEqual(coeff, 1.0)

    def test_find_least_symmetric_row(self):
        """Проверка поиска наименее симметричной строки."""
        diagram = [
            [1, 0, 0, 1],  # 1.0
            [1, 0, 1, 0],  # 0.0
            [1, 1, 0, 1],  # 0.5
            [0, 0, 0, 0],  # 1.0
        ]

        idx, coeff = find_least_symmetric_row(diagram)
        self.assertEqual(idx, 1)
        self.assertEqual(coeff, 0.0)

    def test_get_symmetry_statistics(self):
        """Проверка получения статистики симметрии."""
        diagram = [
            [1, 0, 0, 1],
            [1, 0, 1, 0],
            [1, 1, 1, 1],
            [1, 0, 1, 1],
        ]

        stats = get_symmetry_statistics(diagram)

        self.assertIn('global_symmetry', stats)
        self.assertIn('max', stats)
        self.assertIn('min', stats)
        self.assertIn('most_symmetric_row', stats)
        self.assertIn('least_symmetric_row', stats)

        self.assertAlmostEqual(stats['global_symmetry'], 0.625)
        self.assertEqual(stats['max'], 1.0)
        self.assertEqual(stats['min'], 0.0)
        self.assertEqual(stats['most_symmetric_row'], 0)
        self.assertEqual(stats['least_symmetric_row'], 1)


if __name__ == '__main__':
    unittest.main()