"""Demonstrate basic sorting and numeric helper functions."""

# Bubble sort has been refactored for early termination.
def bubble_sort(values):
    """Sort a list in ascending order in-place."""
    for end in range(len(values) - 1, 0, -1):
        swapped = False

        for i in range(end):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                swapped = True

        if not swapped:
            break

    return values


# sum_of_squares has been simplified using a generator expression.
def sum_of_squares(numbers):
    """Return the sum of the squares of an iterable."""
    return sum(n * n for n in numbers)


import pytest


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
        ([3, -1, 2, -1, 0], [-1, -1, 0, 2, 3]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_mutates_and_returns_the_same_list():
    values = [3, 2, 1]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ((-2, 0, 4), 20),
        ((n for n in [1, 2, 3, 4]), 30),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected

