"""
Модуль для работы с начальными состояниями.
"""

from typing import List, Optional
import random
import os


def load_from_file(filepath: str, width: Optional[int] = None) -> List[int]:
    """
    Загружает начальное состояние из текстового файла.

    Формат файла: строка из 0 и 1, например "101010".
    Пробелы и пустые строки игнорируются.

    Args:
        filepath: Путь к файлу
        width: Ожидаемая ширина (если указана, проверяется соответствие)

    Returns:
        List[int]: Загруженное состояние

    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: Если содержимое файла некорректно
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Удаляем пробелы и пустые строки
    lines = [line.strip() for line in content.split('\n') if line.strip()]

    if not lines:
        raise ValueError(f"File {filepath} is empty")

    # Берем первую непустую строку
    state_str = lines[0]

    # Проверяем, что строка состоит только из 0 и 1
    if not all(ch in '01' for ch in state_str):
        raise ValueError(f"Invalid characters in file {filepath}. Expected only 0 and 1")

    state = [int(ch) for ch in state_str]

    if width is not None and len(state) != width:
        raise ValueError(f"State length {len(state)} does not match expected width {width}")

    return state


def create_random(width: int, seed: Optional[int] = None) -> List[int]:
    """
    Создает случайное начальное состояние.

    Args:
        width: Длина состояния
        seed: Seed для генератора случайных чисел (для воспроизводимости)

    Returns:
        List[int]: Случайное состояние
    """
    if width <= 0:
        raise ValueError(f"Width must be > 0, got {width}")

    if seed is not None:
        random.seed(seed)

    return [random.randint(0, 1) for _ in range(width)]


def create_single_cell(width: int, position: Optional[int] = None) -> List[int]:
    """
    Создает состояние с одной единицей.

    Args:
        width: Длина состояния
        position: Позиция единицы (по умолчанию - центр)

    Returns:
        List[int]: Состояние с одной единицей
    """
    if width <= 0:
        raise ValueError(f"Width must be > 0, got {width}")

    state = [0] * width

    if position is None:
        position = width // 2

    if not 0 <= position < width:
        raise ValueError(f"Position {position} out of range [0, {width - 1}]")

    state[position] = 1
    return state


def create_block(width: int, block_size: int = 3) -> List[int]:
    """
    Создает состояние с блоком единиц в центре.

    Args:
        width: Длина состояния
        block_size: Размер блока (должен быть нечетным)

    Returns:
        List[int]: Состояние с блоком единиц
    """
    if width <= 0:
        raise ValueError(f"Width must be > 0, got {width}")

    if block_size % 2 == 0:
        raise ValueError(f"Block size must be odd, got {block_size}")

    if block_size > width:
        block_size = width

    state = [0] * width
    start = (width - block_size) // 2
    end = start + block_size

    for i in range(start, end):
        state[i] = 1

    return state


def create_from_string(state_str: str) -> List[int]:
    """
    Создает состояние из строки.

    Args:
        state_str: Строка из 0 и 1

    Returns:
        List[int]: Состояние
    """
    if not all(ch in '01' for ch in state_str):
        raise ValueError("String must contain only 0 and 1")

    return [int(ch) for ch in state_str]


def save_to_file(state: List[int], filepath: str) -> None:
    """
    Сохраняет состояние в файл.

    Args:
        state: Состояние
        filepath: Путь для сохранения
    """
    state_str = ''.join(str(bit) for bit in state)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(state_str)