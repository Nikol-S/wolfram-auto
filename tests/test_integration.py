"""
Интеграционные тесты для проверки полного цикла работы приложения.
[Требование variants.pdf: интеграционные тесты на взаимодействие модулей]
"""

import unittest
import os
import tempfile
import subprocess
import sys

class TestIntegration(unittest.TestCase):
    """Проверка работы CLI и создания файлов."""

    def setUp(self):
        # Определяем корневую папку проекта (на уровень выше папки tests)
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.project_root = os.path.dirname(current_dir)

        # Путь к main.py в корне проекта
        self.main_script = os.path.join(self.project_root, "main.py")

        # Создаем временную директорию для вывода
        self.temp_dir = tempfile.TemporaryDirectory()
        self.output_png = os.path.join(self.temp_dir.name, "test_diagram.png")
        self.output_csv = os.path.join(self.temp_dir.name, "test_diagram_symmetry.csv")
        self.output_sym_png = os.path.join(self.temp_dir.name, "test_diagram_symmetry.png")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_full_pipeline_cli(self):
        """Тест: запуск main.py через CLI с анализом симметрии и проверка создания файлов."""
        command = [
            sys.executable, self.main_script,
            "--rule", "90",
            "--width", "51",
            "--depth", "50",
            "--init", "single",
            "--output", self.output_png,
            "--symmetry"
        ]

        # Принудительно говорим Python-скрипту использовать UTF-8 для вывода
        env = os.environ.copy()
        env['PYTHONIOENCODING'] = 'utf-8'

        # Запускаем скрипт, указывая корень проекта как рабочую директорию
        result = subprocess.run(command, capture_output=True, text=True, cwd=self.project_root, env=env, encoding='utf-8')

        # 1. Проверяем, что скрипт отработал без ошибок (код возврата 0)
        self.assertEqual(result.returncode, 0, f"Ошибка CLI: {result.stderr}")

        # 2. Проверяем, что основная диаграмма создана
        self.assertTrue(os.path.exists(self.output_png), "Изображение диаграммы не создано.")

        # 3. Проверяем, что CSV файл с метриками создан
        self.assertTrue(os.path.exists(self.output_csv), "CSV файл не создан.")

        # 4. Проверяем, что график симметрии создан
        self.assertTrue(os.path.exists(self.output_sym_png), "График симметрии не создан.")

    def test_invalid_rule_cli(self):
        """Тест: проверка обработки неверного номера правила."""
        command = [
            sys.executable, self.main_script,
            "--rule", "300",  # Ошибка
            "--output", self.output_png
        ]

        env = os.environ.copy()
        env['PYTHONIOENCODING'] = 'utf-8'

        result = subprocess.run(command, capture_output=True, text=True, cwd=self.project_root, env=env, encoding='utf-8')

        # Скрипт должен завершиться с ошибкой (код возврата 1)
        self.assertEqual(result.returncode, 1)

        output_text = result.stdout or result.stderr
        self.assertIn("Ошибка", output_text)

if __name__ == '__main__':
    unittest.main()