"""
Модуль визуализации диаграмм клеточных автоматов.
"""

from typing import List, Optional, Tuple
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


class DiagramPlotter:
    """
    Класс для визуализации и сохранения диаграмм.
    """

    @staticmethod
    def save_diagram_pil(
            diagram_matrix: List[List[int]],
            output_path: str = "diagram.png",
            scale: int = 1
    ) -> None:
        """
        Сохраняет диаграмму как чистое пиксельное изображение через Pillow.
        (1 пиксель = 1 клетка, без полей и сглаживания).

        Args:
            diagram_matrix: Матрица поколений (depth x width)
            output_path: Путь для сохранения изображения
            scale: Масштаб (1 = 1 пиксель на клетку)
        """
        diagram = np.array(diagram_matrix, dtype=np.uint8)
        depth, width = diagram.shape

        # Увеличиваем масштаб, если нужно
        if scale > 1:
            diagram = np.repeat(np.repeat(diagram, scale, axis=0), scale, axis=1)
            depth, width = diagram.shape

        # Создаем изображение: 0 (мертвая) -> 255 (белый), 1 (живая) -> 0 (черный)
        img = Image.fromarray((1 - diagram) * 255, mode='L')
        img.save(output_path)

    @staticmethod
    def plot_symmetry_analysis(
            symmetry_data: List[float],
            output_path: str = "symmetry_analysis.png"
    ) -> None:
        """
        Строит график анализа симметрии.

        Args:
            symmetry_data: Список коэффициентов симметрии для каждого поколения
            output_path: Путь для сохранения графика
        """
        plt.figure(figsize=(10, 6))
        plt.plot(symmetry_data, linewidth=2, color='blue')
        plt.axhline(y=1.0, color='red', linestyle='--', label='Идеальная симметрия')
        plt.axhline(y=0.5, color='orange', linestyle='--', alpha=0.5, label='Средняя симметрия')

        plt.xlabel('Поколение', fontsize=12)
        plt.ylabel('Коэффициент симметрии', fontsize=12)
        plt.title('Сабат Н.И. БИС-24-3 (Клеточный автомат Вольфрама) Анализ симметрии диаграммы', fontsize=14)
        plt.grid(True, alpha=0.3)
        plt.legend()

        plt.tight_layout()
        plt.savefig(output_path, dpi=300)
        plt.close()

    @staticmethod
    def create_combined_diagram(
            diagram_matrix: List[List[int]],
            symmetry_data: List[float],
            rule_number: int,
            output_path: str = "combined.png"
    ) -> None:
        """
        Создает комбинированный график: диаграмма + график симметрии.
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12),
                                       gridspec_kw={'height_ratios': [3, 1]})

        # Диаграмма
        diagram = np.array(diagram_matrix, dtype=np.uint8)
        ax1.imshow(diagram, cmap='gray_r', aspect='auto', interpolation='none')
        ax1.set_xticks([])
        ax1.set_yticks([])
        ax1.set_title(f'Правило {rule_number} - Пространственно-временная диаграмма', fontsize=14)

        # График симметрии
        ax2.plot(symmetry_data, linewidth=2, color='blue')
        ax2.axhline(y=1.0, color='red', linestyle='--', label='Идеальная симметрия')
        ax2.set_xlabel('Поколение', fontsize=12)
        ax2.set_ylabel('Коэффициент симметрии', fontsize=12)
        ax2.set_title('Анализ симметрии', fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.legend()

        plt.tight_layout()
        plt.savefig(output_path, dpi=300)
        plt.close()