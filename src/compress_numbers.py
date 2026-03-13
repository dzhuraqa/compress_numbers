def compress_numbers(numbers: list) -> list:
    """
    Возвращает массив, в котором удалены идущие подряд дубликаты
    """
    res = []
    numbers_copy = [str(num) for num in numbers]
    for index, num in enumerate(numbers_copy):
        if index != len(numbers_copy) - 1:
            if int(num) != int(numbers_copy[index + 1]):
                res.append(int(num))
        else:
            res.append(int(num))
    return res