"""Small demonstrations of a bubble sort and sum-of-squares calculation."""


def bubble_sort(values):
    # This function has been refactored.
    """Return a sorted copy of a sequence using bubble sort.

    Args:
        values: The sequence to sort.

    Returns:
        A new list containing the values in ascending order.
    """
    sorted_values = values.copy()
    end = len(sorted_values)

    while end > 1:
        last_swap = 0

        for i in range(end - 1):
            if sorted_values[i] > sorted_values[i + 1]:
                sorted_values[i], sorted_values[i + 1] = (
                    sorted_values[i + 1],
                    sorted_values[i],
                )
                last_swap = i + 1

        if last_swap == 0:
            break

        end = last_swap

    return sorted_values


def sum_of_squares(numbers):
    # This function has been simplified.
    """Return the sum of the squares in a sequence of numbers.

    Args:
        numbers: The numeric values to square and sum.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)


if __name__ == "__main__":
    print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))