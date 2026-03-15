from itertools import groupby


def compress_numbers(numbers: list) -> list:
    """
    Возвращает массив, в котором удалены идущие подряд дубликаты
    """
    return [key for key, _ in groupby(numbers)]