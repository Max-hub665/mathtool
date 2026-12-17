import math

MAX_VALUE = 10_000


def solve(a, b, c):
    """Вернуть вид уравнения, дискриминант и список корней."""
    for name, value in {"A": a, "B": b, "C": c}.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")

    if a == 0:
        if b == 0:
            raise ValueError("это не уравнение, неизвестное отсутствует")
        return "линейное", None, [-c / b]

    d = b * b - 4 * a * c
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        roots = [x1, x2]
    elif d == 0:
        roots = [-b / (2 * a)]
    else:
        roots = []
    return "квадратное", d, roots
