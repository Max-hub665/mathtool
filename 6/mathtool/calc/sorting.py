from calc.arrays import MIN_VALUE, MAX_VALUE


def before(a, b, descending):
    """Проверить, должен ли a стоять раньше b."""
    if descending:
        return a > b
    return a < b


def bubble(values, descending=False):
    """Менять соседей местами, пока они стоят в неверном порядке."""
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if before(values[i + 1], values[i], descending):
                values[i], values[i + 1] = values[i + 1], values[i]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """Найти лучший элемент оставшейся части и поставить первым."""
    for i in range(len(values) - 1):
        best = i
        for j in range(i + 1, len(values)):
            if before(values[j], values[best], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Вставить каждый следующий элемент в упорядоченную часть."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        while j > 0 and before(current, values[j - 1], descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values, descending=False):
    """Посчитать повторы и восстановить список по счётчикам."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1

    positions = range(len(counts))
    if descending:
        positions = reversed(positions)
    index = 0
    for position in positions:
        for repeat in range(counts[position]):
            values[index] = position + MIN_VALUE
            index += 1


def quick(values, descending=False):
    """Разделить список по опорному значению и упорядочить части."""
    quick_part(values, 0, len(values) - 1, descending)


def quick_part(values, left, right, descending):
    while left < right:
        pivot = values[(left + right) // 2]
        i, j = left, right
        while i <= j:
            while before(values[i], pivot, descending):
                i += 1
            while before(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1

        # Рекурсия идёт в меньшую часть, большая остаётся в цикле.
        if j - left < right - i:
            quick_part(values, left, j, descending)
            left = i
        else:
            quick_part(values, i, right, descending)
            right = j


def merge(values, descending=False):
    """Упорядочить половины списка и соединить их."""
    merge_part(values, 0, len(values) - 1, descending)


def merge_part(values, left, right, descending):
    if left >= right:
        return
    middle = (left + right) // 2
    merge_part(values, left, middle, descending)
    merge_part(values, middle + 1, right, descending)

    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    result.extend(values[i:middle + 1])
    result.extend(values[j:right + 1])
    values[left:right + 1] = result


def sift_down(values, i, size, descending):
    """Восстановить кучу, опуская элемент к подходящему потомку."""
    while True:
        best = i
        for child in (2 * i + 1, 2 * i + 2):
            if child < size and before(values[best], values[child], descending):
                best = child
        if best == i:
            return
        values[i], values[best] = values[best], values[i]
        i = best


def heap(values, descending=False):
    """Построить кучу и по очереди переносить её корень в конец."""
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(values, i, n, descending)

    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        sift_down(values, 0, end, descending)


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
    "merge": merge,
    "heap": heap,
}
