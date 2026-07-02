"""
Модуль тестирования класса WolframAutomaton.
"""

import unittest
from core.automaton import WolframAutomaton


class TestWolframAutomaton(unittest.TestCase):
    """Тесты для класса WolframAutomaton."""

    def test_init_valid_rule(self):
        """Проверка инициализации с корректным правилом."""
        automaton = WolframAutomaton(30, [0, 1, 0])
        self.assertEqual(automaton.rule_number, 30)
        self.assertEqual(automaton.state, [0, 1, 0])
        self.assertEqual(automaton.width, 3)

    def test_init_invalid_rule(self):
        """Проверка инициализации с некорректным правилом."""
        with self.assertRaises(ValueError):
            WolframAutomaton(-1, [0, 1, 0])
        with self.assertRaises(ValueError):
            WolframAutomaton(256, [0, 1, 0])

    def test_init_invalid_state(self):
        """Проверка инициализации с некорректным состоянием."""
        with self.assertRaises(ValueError):
            WolframAutomaton(30, [0, 2, 1])
        with self.assertRaises(ValueError):
            WolframAutomaton(30, [0, 'a', 1])

    def test_get_next_cell_state(self):
        """Проверка вычисления состояния следующей клетки."""
        # Для правила 30 (бинарное: 00011110)
        # Индексы: 7 6 5 4 3 2 1 0
        # Значения: 0 0 0 1 1 1 1 0
        automaton = WolframAutomaton(30, [0, 0, 0])

        # (0,0,0) -> индекс 0 -> бит 0
        self.assertEqual(automaton._get_next_cell_state(0, 0, 0), 0)
        # (0,0,1) -> индекс 1 -> бит 1
        self.assertEqual(automaton._get_next_cell_state(0, 0, 1), 1)
        # (0,1,0) -> индекс 2 -> бит 1
        self.assertEqual(automaton._get_next_cell_state(0, 1, 0), 1)
        # (0,1,1) -> индекс 3 -> бит 1
        self.assertEqual(automaton._get_next_cell_state(0, 1, 1), 1)
        # (1,0,0) -> индекс 4 -> бит 1
        self.assertEqual(automaton._get_next_cell_state(1, 0, 0), 1)
        # (1,0,1) -> индекс 5 -> бит 0
        self.assertEqual(automaton._get_next_cell_state(1, 0, 1), 0)
        # (1,1,0) -> индекс 6 -> бит 0
        self.assertEqual(automaton._get_next_cell_state(1, 1, 0), 0)
        # (1,1,1) -> индекс 7 -> бит 0
        self.assertEqual(automaton._get_next_cell_state(1, 1, 1), 0)

    def test_evolve_rule_30_single_cell(self):
        """Проверка эволюции для правила 30 (классический тест)."""
        # Начальное состояние: одна единица в центре
        automaton = WolframAutomaton(30, [0, 0, 0, 0, 1, 0, 0, 0, 0])

        # Поколение 1 (известный результат для правила 30)
        gen1 = automaton.evolve()
        expected_gen1 = [0, 0, 0, 1, 1, 1, 0, 0, 0]
        self.assertEqual(gen1, expected_gen1)

        # Поколение 2
        gen2 = automaton.evolve()
        expected_gen2 = [0, 0, 1, 1, 0, 0, 1, 0, 0]
        self.assertEqual(gen2, expected_gen2)

    def test_evolve_rule_90(self):
        """Проверка эволюции для правила 90 (известный паттерн)."""
        automaton = WolframAutomaton(90, [0, 0, 0, 1, 0, 0, 0])

        # Правило 90: new = left XOR right
        gen1 = automaton.evolve()
        expected_gen1 = [0, 0, 1, 0, 1, 0, 0]
        self.assertEqual(gen1, expected_gen1)

        gen2 = automaton.evolve()
        expected_gen2 = [0, 1, 0, 0, 0, 1, 0]
        self.assertEqual(gen2, expected_gen2)

    def test_boundary_conditions(self):
        """Проверка периодических граничных условий."""
        automaton = WolframAutomaton(30, [1, 0, 0])

        # Для ширины 3, i=0: left = state[-1] = 0, right = state[1] = 0
        gen1 = automaton.evolve()
        # (0,1,0) -> индекс 2 -> бит 1 для правила 30
        self.assertEqual(gen1[0], 1)

    def test_generate_diagram(self):
        """Проверка генерации диаграммы."""
        automaton = WolframAutomaton(30, [0, 1, 0])
        diagram = automaton.generate_diagram(5)

        self.assertEqual(len(diagram), 5)
        self.assertEqual(len(diagram[0]), 3)

        # Проверяем, что первая строка - начальное состояние
        self.assertEqual(diagram[0], [0, 1, 0])

    def test_generate_diagram_invalid_depth(self):
        """Проверка генерации диаграммы с некорректной глубиной."""
        automaton = WolframAutomaton(30, [0, 1, 0])

        with self.assertRaises(ValueError):
            automaton.generate_diagram(0)

    def test_reset_state(self):
        """Проверка сброса состояния."""
        automaton = WolframAutomaton(30, [0, 1, 0])

        # Изменяем состояние
        automaton.evolve()
        self.assertNotEqual(automaton.state, [0, 1, 0])

        # Сбрасываем
        automaton.reset_state([1, 0, 1])
        self.assertEqual(automaton.state, [1, 0, 1])

    def test_reset_state_invalid_length(self):
        """Проверка сброса состояния с некорректной длиной."""
        automaton = WolframAutomaton(30, [0, 1, 0])

        with self.assertRaises(ValueError):
            automaton.reset_state([1, 0])

    def test_width_1(self):
        """Проверка работы с шириной 1."""
        automaton = WolframAutomaton(30, [1])

        # При ширине 1 все соседи - это сама клетка
        gen1 = automaton.evolve()
        # (1,1,1) -> индекс 7 -> бит 0 для правила 30
        self.assertEqual(gen1, [0])

        gen2 = automaton.evolve()
        # (0,0,0) -> индекс 0 -> бит 0 для правила 30
        self.assertEqual(gen2, [0])


if __name__ == '__main__':
    unittest.main()