# Compress numbers function with tests

Проект реализует функцию, которая принимает массив чисел и возвращает новый массив, в котором удалены идущие подряд дубликаты.
Функция покрыта тестами на pytest, которые проверяют обработку входных данных и корректность вычислений.

## Установка

1. Клонируйте репозиторий:
   ```
   git clone https://github.com/dzhuraqa/compress_numbers.git
   cd compress_numbers
   ```
3. Создайте и активируйте виртуальное окружение:
      - Windows:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
      - Linux\MacOS:
   ```
   python -m venv venv
   source venv/bin/activate
   ```
5. Установите зависимости:
   ```
   pip install -r requirements.txt
   ```

## Запуск тестов

  Запустите тесты, находясь в корне проекта:
  ```
  python -m pytest -v
  ```

## Структура проекта

- /src/: Основной код проекта.
- /tests/: Тесты проекта.
- requirements.txt: Список зависимостей проекта.
- README.md: Описание проекта.
