"""
Модуль для анализа симметрии диаграмм клеточных автоматов.
"""

from typing import List, Tuple, Optional, Dict
import numpy as np
import csv


def analyze_symmetry(diagram_matrix: List[List[int]]) -> Tuple[List[float], float]:
    """
    Анализирует симметрию диаграммы относительно вертикальной оси.
    """
    if not diagram_matrix:
        return [], 0.0

    depth = len(diagram_matrix)
    symmetry_coefficients = []

    for row in diagram_matrix:
        coeff = calculate_row_symmetry(row)
        symmetry_coefficients.append(coeff)

    global_symmetry = sum(symmetry_coefficients) / depth if depth > 0 else 0.0
    return symmetry_coefficients, global_symmetry


def calculate_row_symmetry(row: List[int]) -> float:
    """
    Вычисляет коэффициент симметрии для одной строки.
    """
    width = len(row)
    if width == 0:
        return 0.0
    if width == 1:
        return 1.0

    half = width // 2
    diff = 0

    for i in range(half):
        if row[i] != row[width - 1 - i]:
            diff += 1

    max_diff = half
    if max_diff == 0:
        return 1.0

    return round(1.0 - (diff / max_diff), 4)


def find_most_symmetric_row(diagram_matrix: List[List[int]]) -> Tuple[int, float]:
    """Находит наиболее симметричное поколение в диаграмме."""
    coefficients, _ = analyze_symmetry(diagram_matrix)
    if not coefficients:
        return -1, 0.0
    max_coeff = max(coefficients)
    max_idx = coefficients.index(max_coeff)
    return max_idx, max_coeff


def find_least_symmetric_row(diagram_matrix: List[List[int]]) -> Tuple[int, float]:
    """Находит наименее симметричное поколение в диаграмме."""
    coefficients, _ = analyze_symmetry(diagram_matrix)
    if not coefficients:
        return -1, 0.0
    min_coeff = min(coefficients)
    min_idx = coefficients.index(min_coeff)
    return min_idx, min_coeff


def get_symmetry_statistics(diagram_matrix: List[List[int]]) -> Dict:
    """Получает полную статистику симметрии диаграммы."""
    coefficients, global_symmetry = analyze_symmetry(diagram_matrix)
    if not coefficients:
        return {
            'global_symmetry': 0.0, 'average': 0.0, 'max': 0.0, 'min': 0.0, 'std': 0.0,
            'most_symmetric_row': -1, 'least_symmetric_row': -1
        }

    most_idx, most_val = find_most_symmetric_row(diagram_matrix)
    least_idx, least_val = find_least_symmetric_row(diagram_matrix)

    return {
        'global_symmetry': global_symmetry,
        'average': sum(coefficients) / len(coefficients),
        'max': max(coefficients),
        'min': min(coefficients),
        'std': float(np.std(coefficients)) if len(coefficients) > 1 else 0.0,
        'most_symmetric_row': most_idx,
        'most_symmetric_value': most_val,
        'least_symmetric_row': least_idx,
        'least_symmetric_value': least_val
    }


def save_symmetry_to_csv(symmetry_coefficients: List[float], filepath: str) -> None:
    """
    Сохраняет коэффициенты симметрии в CSV файл.
    [Требование variants.pdf: хранение данных в файловой системе]
    """
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['generation', 'symmetry_coefficient'])
        for i, coeff in enumerate(symmetry_coefficients):
            writer.writerow([i, coeff])