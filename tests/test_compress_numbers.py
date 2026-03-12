import pytest

from src.compress_numbers import compress_numbers


def test_compress_numbers_example_1():
    expected_res = [1, 2, 3]
    res = compress_numbers([1, 1, 2, 2, 3])
    assert res == expected_res

def test_compress_numbers_example_2():
    expected_res = [0, 1, 0]
    res = compress_numbers([0, 0, 1, 1, 0])
    assert res == expected_res