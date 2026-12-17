import math

MAX_COUNT = 20
MAX_ABS = 10_000


def count(numbers):
    return len(numbers)


def total(numbers):
    result = 0
    for number in numbers:
        result += number
    return result


def average(numbers):
    return total(numbers) / len(numbers)


def square_sum(numbers):
    result = 0
    for number in numbers:
        result += number ** 2
    return result


def square_mean(numbers):
    return math.sqrt(square_sum(numbers) / len(numbers))


def deviation_sum(numbers):
    mean = average(numbers)
    result = 0
    for number in numbers:
        result += (number - mean) ** 2
    return result


def variance(numbers):
    return deviation_sum(numbers) / len(numbers)


def rms_deviation(numbers):
    return math.sqrt(variance(numbers))


def sample_deviation(numbers):
    if len(numbers) == 1:
        return None
    return math.sqrt(deviation_sum(numbers) / (len(numbers) - 1))


def positive_count(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count


def negative_count(numbers):
    count = 0
    for number in numbers:
        if number < 0:
            count += 1
    return count


# У каждой строки есть подпись, функция и формат числа.
INDICATORS = [
    ("Количество", count, "d"),
    ("Сумма", total, ".3f"),
    ("Ср. арифм.", average, ".3f"),
    ("Сумма кв.", square_sum, ".3f"),
    ("Ср. кв.", square_mean, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", rms_deviation, ".3f"),
    ("Станд. откл.", sample_deviation, ".3f"),
    ("Наименьшее", min, ".3f"),
    ("Наибольшее", max, ".3f"),
    ("Положительных", positive_count, "d"),
    ("Отрицательных", negative_count, "d"),
]
