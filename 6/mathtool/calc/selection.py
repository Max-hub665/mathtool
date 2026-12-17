import random


def partition(values, left, right, rng):
    """Поставить опорный элемент на его окончательное место."""
    pivot_index = rng.randint(left, right)
    values[pivot_index], values[right] = values[right], values[pivot_index]
    pivot = values[right]

    first_greater = left
    for index in range(left, right):
        if values[index] <= pivot:
            values[first_greater], values[index] = values[index], values[first_greater]
            first_greater += 1

    values[first_greater], values[right] = values[right], values[first_greater]
    return first_greater


def statistic(values, k, seed=None):
    """Найти k-е наименьшее значение без полной сортировки."""
    if not isinstance(k, int) or isinstance(k, bool) or not 1 <= k <= len(values):
        raise ValueError(f"k должно быть целым числом от 1 до {len(values)}")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        pivot_index = partition(values, left, right, rng)
        if target == pivot_index:
            return values[pivot_index]
        if target < pivot_index:
            right = pivot_index - 1
        else:
            left = pivot_index + 1
    return values[left]
