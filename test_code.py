from main import bubble_sort, sum_of_squares


def test_bubble_sort():
    test_cases = [
        ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([2, 2, 1, 2], [1, 2, 2, 2]),
        ([], []),
    ]

    for values, expected in test_cases:
        assert bubble_sort(values) == expected


def test_bubble_sort_does_not_mutate_input():
    values = [3, 1, 2]

    result = bubble_sort(values)

    assert result == [1, 2, 3]
    assert values == [3, 1, 2]


def test_sum_of_squares():
    test_cases = [
        ([1, 2, 3], 14),
        ([-2, 3], 13),
        ([0, 0, 0], 0),
        ([], 0),
    ]

    for numbers, expected in test_cases:
        assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_a_generator():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14
