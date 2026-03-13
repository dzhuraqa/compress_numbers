def compress_numbers(numbers: list) -> list:
    """
    Возвращает массив, в котором удалены идущие подряд дубликаты
    """
    res = []
    for index, num in enumerate(numbers):
        try:
            if num != numbers[index + 1]:
                res.append(num)
        except IndexError:
            res.append(num)
    return res