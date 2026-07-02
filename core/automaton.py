"""
Модуль ядра клеточного автомата Вольфрама.
Содержит класс WolframAutomaton для генерации поколений.
"""

from typing import List, Optional
import numpy as np


class WolframAutomaton:
    """
    Класс, реализующий одномерный клеточный автомат Вольфрама.

    Атрибуты:
        rule_number (int): Номер правила от 0 до 255
        state (List[int]): Текущее состояние автомата (список из 0 и 1)
        width (int): Ширина строки (количество клеток)
    """

    def __init__(self, rule_number: int, initial_state: List[int]):
        """
        Инициализация автомата.

        Args:
            rule_number: Номер правила (0-255)
            initial_state: Начальное состояние (список из 0 и 1)

        Raises:
            ValueError: Если rule_number вне диапазона 0-255
            ValueError: Если initial_state содержит значения не равные 0 или 1
        """
        if not 0 <= rule_number <= 255:
            raise ValueError(f"Правило дожно быть между 0 и 255, а не {rule_number}")

        if not all(bit in (0, 1) for bit in initial_state):
            raise ValueError("состояния должны быть только 0 и 1")

        self.rule_number = rule_number
        self.state = initial_state.copy()
        self.width = len(initial_state)

    def _get_next_cell_state(self, left: int, center: int, right: int) -> int:
        """
        Вычисляет состояние следующей клетки на основе трех соседей.

        Args:
            left: Состояние левой клетки (0 или 1)
            center: Состояние центральной клетки (0 или 1)
            right: Состояние правой клетки (0 или 1)

        Returns:
            int: Новое состояние клетки (0 или 1)
        """
        # Создаем индекс от 0 до 7
        # Например, (1, 0, 1) -> 101 (бинарное) -> 5 (десятичное)
        index = (left << 2) | (center << 1) | right

        # Извлекаем бит из rule_number по позиции index
        # Для правила 30 (00011110) бит на позиции 5 равен 1
        return (self.rule_number >> index) & 1

    def evolve(self) -> List[int]:
        """
        Генерирует следующее поколение на основе текущего состояния.
        Используются периодические граничные условия.

        Returns:
            List[int]: Новое состояние (следующее поколение)
        """
        new_state = []
        width = self.width

        for i in range(width):
            # Периодические граничные условия
            left = self.state[(i - 1) % width]
            center = self.state[i]
            right = self.state[(i + 1) % width]

            new_state.append(self._get_next_cell_state(left, center, right))

        # Обновляем текущее состояние
        self.state = new_state
        return new_state

    def generate_diagram(self, depth: int) -> List[List[int]]:
        """
        Генерирует пространственно-временную диаграмму.

        Args:
            depth: Количество поколений (глубина диаграммы)

        Returns:
            List[List[int]]: Матрица размером depth x width
                Каждая строка - поколение

        Raises:
            ValueError: Если depth < 1
        """
        if depth < 1:
            raise ValueError(f"Глубина должна быть >= 1, а не {depth}")

        # Сохраняем начальное состояние
        diagram = [self.state.copy()]

        # Генерируем последующие поколения
        for _ in range(depth - 1):
            self.evolve()
            diagram.append(self.state.copy())

        return diagram

    def reset_state(self, new_state: Optional[List[int]] = None):
        """
        Сбрасывает состояние автомата.

        Args:
            new_state: Новое начальное состояние (если None, состояние не меняется)
        """
        if new_state is not None:
            if not all(bit in (0, 1) for bit in new_state):
                raise ValueError("состояния должны содержать только 0 и 1")
            if len(new_state) != self.width:
                raise ValueError(f"Длина должна быть {self.width}")
            self.state = new_state.copy()