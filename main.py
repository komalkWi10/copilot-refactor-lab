"""Demonstrate basic sorting and numeric helper functions."""

# Bubble sort has been refactored for early termination.
def bubble_sort(values):
    """Sort a list in ascending order in-place.

    Args:
        values: The list of comparable values to sort.

    Returns:
        The same list, sorted in ascending order.

    Raises:
        TypeError: If list elements cannot be compared or assigned.
    """
    end = len(values) - 1

    while end > 0:
        last_swap = 0

        for i in range(end):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                last_swap = i + 1

        if last_swap == 0:
            break

        end = last_swap - 1

    return values


# sum_of_squares has been simplified using a generator expression.
def sum_of_squares(numbers):
    """Calculate the sum of the squares of an iterable of numbers.

    Args:
        numbers: An iterable containing numbers.

    Returns:
        The sum of each number multiplied by itself.

    Raises:
        TypeError: If an item in numbers cannot be multiplied or summed.
    """
    return sum(n * n for n in numbers)


if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(numbers))
