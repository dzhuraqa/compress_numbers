import pytest
from src.compress_numbers import compress_numbers


def test_input_not_modified():
    data = [1, 1, 2, 2]
    original = data.copy()
    compress_numbers(data)
    assert data == original


@pytest.mark.parametrize("input_list, expected_res",
                         [
                             ([1, 1, 2, 2, 3], [1, 2, 3]),
                             ([0, 0, 1, 1, 0], [0, 1, 0]),
                             ([1, 1, 1, 2, 3], [1, 2, 3]),
                             ([1, 2, 2, 2, 3], [1, 2, 3]),
                             ([1, 2, 3, 3, 3], [1, 2, 3]),
                             ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
                             ([1, 2, 1, 2, 1], [1, 2, 1, 2, 1]),
                             ([1, 1, 1, 1, 1], [1]),
                             ([1], [1]),
                             ([], []),
                         ],
                         ids=[
                             'example_1',
                             'example_2',
                             'duplicates_start',
                             'duplicates_middle',
                             'duplicates_end',
                             'no_duplicates',
                             'no_duplicates_alternating_values',
                             'only_duplicates',
                             'single_element',
                             'empty_list',
                         ])
def test_compress_numbers(input_list, expected_res):
    assert compress_numbers(input_list) == expected_res
