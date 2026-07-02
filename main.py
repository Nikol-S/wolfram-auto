#!/usr/bin/env python3
"""
Главный исполняемый файл для генерации диаграмм клеточных автоматов Вольфрама.
"""

import argparse
import sys
import os

from core.automaton import WolframAutomaton
from visualizer.plotter import DiagramPlotter
from utils import state_loader
from utils.symmetry_analyzer import analyze_symmetry, get_symmetry_statistics, save_symmetry_to_csv


def parse_arguments():
    parser = argparse.ArgumentParser(
        description='Генерация пространственно-временных диаграмм клеточных автоматов Вольфрама',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры:
  python main.py --rule 30 --width 100 --depth 50
  python main.py --rule 90 --init random --seed 42 --output rule90.png
  python main.py --rule 110 --init block --width 200 --depth 100 --symmetry
        """
    )

    parser.add_argument('--rule', '-r', type=int, required=True, help='Номер правила (0-255)')
    parser.add_argument('--width', '-w', type=int, default=101, help='Ширина диаграммы. По умолчанию: 101')
    parser.add_argument('--depth', '-d', type=int, default=200, help='Глубина диаграммы. По умолчанию: 100')
    parser.add_argument('--init', '-i', type=str, default='single',
                        help='Тип или файл начального состояния (single, random, block, путь к файлу)')
    parser.add_argument('--output', '-o', type=str, default='output/diagram.png',
                        help='Путь для сохранения диаграммы. По умолчанию:  output/diagram.png')
    parser.add_argument('--scale', '-s', type=int, default=2, help='Масштаб изображения. По умолчанию: 1')
    parser.add_argument('--symmetry', '-sym', action='store_true',
                        help='Выполнить анализ симметрии и сохранить график + CSV')
    parser.add_argument('--combined', '-c', action='store_true',
                        help='Создать комбинированный график (диаграмма + анализ симметрии)')
    parser.add_argument('--seed', type=int, default=None, help='Seed для генерации случайного состояния')
    parser.add_argument('--verbose', '-v', action='store_true', help='Выводить подробную информацию')

    return parser.parse_args()


def load_initial_state(init_type: str, width: int, seed: int = None) -> list:
    if init_type == 'single':
        return state_loader.create_single_cell(width)
    elif init_type == 'random':
        return state_loader.create_random(width, seed)
    elif init_type == 'block':
        return state_loader.create_block(width, block_size=3)
    else:
        return state_loader.load_from_file(init_type, width)


def main():
    args = parse_arguments()

    if not 0 <= args.rule <= 255:
        print(f"Ошибка: Номер правила должен быть от 0 до 255, получено {args.rule}")
        sys.exit(1)

    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir) #создание папки если её не было или была удалена

    try:
        initial_state = load_initial_state(args.init, args.width, args.seed)

        if args.verbose:
            print(f"Сабат Н.И. группа БИС-24-3")
            print(f"=== Клеточный автомат Вольфрама ===")
            print(f"Правило: {args.rule} | Ширина: {args.width} | Глубина: {args.depth}")
            print(f"Инициализация: {args.init} | Сохранение в: {args.output}\n")

        automaton = WolframAutomaton(args.rule, initial_state)
        diagram = automaton.generate_diagram(args.depth)

        # 1. Сохраняем основную диаграмму через PIL (чистые пиксели)
        if args.verbose:
            print("Генерация пиксельной диаграммы (Pillow)...")
        DiagramPlotter.save_diagram_pil(diagram, args.output, args.scale)
        if args.verbose:
            print(f"Диаграмма сохранена в {args.output}")

        # 2. Анализ симметрии
        if args.symmetry or args.combined:
            if args.verbose:
                print("\nВыполнение анализа симметрии...")

            coefficients, global_symmetry = analyze_symmetry(diagram)
            stats = get_symmetry_statistics(diagram)

            # Сохранение данных в CSV [Требование методички]
            csv_output = args.output.replace('.png', '_symmetry.csv')
            save_symmetry_to_csv(coefficients, csv_output)

            if args.verbose:
                print(f"Глобальный коэффициент симметрии: {global_symmetry:.4f}")
                print(f"Максимальная симметрия: {stats['max']:.4f} (поколение {stats['most_symmetric_row']})")
                print(f"Минимальная симметрия: {stats['min']:.4f} (поколение {stats['least_symmetric_row']})")
                print(f"CSV данные сохранены в {csv_output}")

            if args.symmetry:
                sym_output = args.output.replace('.png', '_symmetry.png')
                DiagramPlotter.plot_symmetry_analysis(coefficients, sym_output)
                if args.verbose:
                    print(f"График симметрии сохранен в {sym_output}")

            if args.combined:
                combined_output = args.output.replace('.png', '_combined.png')
                DiagramPlotter.create_combined_diagram(diagram, coefficients, args.rule, combined_output)
                if args.verbose:
                    print(f"Комбинированный график сохранен в {combined_output}")

        if args.verbose:
            print("\nГотово!")

    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()