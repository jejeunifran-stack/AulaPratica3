def double_even_numbers(numbers):
    """
    Doubles all even numbers in the given list.

    Args:
        numbers (list): A list of integers.

    Returns:
        list: A new list with even numbers doubled.
    """
    result = []
    for number in numbers:
        if number % 2 == 0:
            result.append(number * 2)
    return result
