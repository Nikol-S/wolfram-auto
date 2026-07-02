# Используем официальный образ Python с минимальной версией
FROM python:3.10-slim

# Устанавливаем рабочую директорию внутри контейнера
WORKDIR /app

# Копируем файл с зависимостями и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь код проекта в рабочую директорию
COPY . .

# Создаем директорию для выходных файлов
RUN mkdir -p /app/output

# Команда для запуска приложения
ENTRYPOINT ["python", "main.py"]
CMD ["--help"]

# Точка монтирования для выходных файлов
VOLUME ["/app/output"]