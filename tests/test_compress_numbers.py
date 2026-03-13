import pytest
from src.compress_numbers import compress_numbers


def test_compress_numbers_example_1():
    """
    Проверка работы функции compress_numbers с массивом из первого примера в условии задачи
    """
    expected_res = [1, 2, 3]
    res = compress_numbers([1, 1, 2, 2, 3])
    assert res == expected_res


def test_compress_numbers_example_2():
    """
    Проверка работы функции compress_numbers с массивом из второго примера в условии задачи
    """
    expected_res = [0, 1, 0]
    res = compress_numbers([0, 0, 1, 1, 0])
    assert res == expected_res


def test_compress_numbers_all_numbers_equal_list():
    """
    Проверка работы функции compress_numbers с массивом одинаковых чисел
    """
    expected_res = [1]
    res = compress_numbers([1, 1, 1, 1, 1])
    assert res == expected_res


def test_compress_numbers_single_element_list():
    """
    Проверка работы функции compress_numbers с массивом из одного числа
    """
    expected_res = [1]
    res = compress_numbers([1])
    assert res == expected_res


def test_compress_numbers_without_duplicates():
    """
    Проверка работы функции compress_numbers с массивом без дубликатов
    """
    expected_res = [1, 2, 3, 4, 5]
    res = compress_numbers([1, 2, 3, 4, 5])
    assert res == expected_res


def test_compress_numbers_empty_list():
    """
    Проверка работы функции compress_numbers с пустым массивом
    """
    expected_res = []
    res = compress_numbers([])
    assert res == expected_res


def test_compress_numbers_type():
    """
    Проверка типа возвращаемых данных у функции compress_numbers
    """
    res = compress_numbers([1, 2])
    assert isinstance(res, list)