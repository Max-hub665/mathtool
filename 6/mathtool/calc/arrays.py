import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создать список из случайных целых чисел."""
    generator = random.Random(seed)
    values = []
    for i in range(count):
        values.append(generator.randint(low, high))
    return values


def is_ascending(values):
    """Проверить порядок соседних элементов."""
    for i in range(1, len(values)):
        if values[i - 1] > values[i]:
            return False
    return True


def shuffle(values, seed=None):
    """Перемешать список на месте алгоритмом Фишера–Йетса."""
    rng = random.Random(seed)
    for index in range(len(values) - 1, 0, -1):
        other = rng.randint(0, index)
        values[index], values[other] = values[other], values[index]


def binary_search(values, target):
    """Вернуть индекс найденного элемента или None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None
