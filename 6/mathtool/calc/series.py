MAX_TERMS = 10_000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100_000


def third(n):
    return (-1) ** (n + 1) / (3 * n)


def sqplus(n):
    return (-1) ** (n + 1) / (n ** 2 + 1)


FORMULAS = {
    "third": (third, "S = 1/3 - 1/6 + 1/9 - 1/12 + ..."),
    "sqplus": (sqplus, "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."),
}


def sum_series(term, terms, eps):
    """Сложить слагаемые по количеству или до нужной точности."""
    result = 0
    if terms is not None:
        for n in range(1, terms + 1):
            result += term(n)
        return result, terms

    for n in range(1, MAX_ITERATIONS + 1):
        current = term(n)
        result += current
        # Последнее маленькое слагаемое уже вошло в сумму.
        if abs(current) < eps:
            return result, n
    raise ValueError("точность не достигнута")
