import math

MAX_STEPS = 100_000


def ratio(x):
    return x / (x + 1)


def root(x):
    return math.sqrt(x ** 2 + 1)


FORMULAS = {
    "ratio": (ratio, "F(x) = x / (x + 1)", 0, 20, True),
    "root": (root, "F(x) = sqrt(x^2 + 1)", -5, 5, False),
}


def integrate(function, start, end, steps):
    """Приблизить интеграл площадями левых прямоугольников."""
    width = (end - start) / steps
    result = 0
    for i in range(steps):
        x = start + i * width
        result += function(x) * width
    return result
