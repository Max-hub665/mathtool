import argparse

from calc import arrays, integration, series
from calc.sorting import METHODS


def make_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Расчёты над уравнениями и числовыми последовательностями",
    )
    commands = parser.add_subparsers(dest="command")

    solve = commands.add_parser("solve", help="решить уравнение")
    solve.add_argument("-a", type=int, help="коэффициент A")
    solve.add_argument("-b", type=int, help="коэффициент B")
    solve.add_argument("-c", type=int, help="коэффициент C")

    stats = commands.add_parser("stats", help="вычислить показатели ряда чисел")
    stats.add_argument("--input", help="файл с числами")

    series_command = commands.add_parser("series", help="найти сумму ряда")
    series_command.add_argument("--func", choices=series.FORMULAS, required=True, help="название ряда")
    stop = series_command.add_mutually_exclusive_group(required=True)
    stop.add_argument("--terms", type=int, help="количество слагаемых")
    stop.add_argument("--eps", type=float, help="порог модуля слагаемого")

    integral = commands.add_parser("integrate", help="вычислить интеграл")
    integral.add_argument("--func", choices=integration.FORMULAS, required=True, help="имя функции")
    integral.add_argument("--from", dest="start", type=float, required=True, help="нижний предел")
    integral.add_argument("--to", dest="end", type=float, required=True, help="верхний предел")
    integral.add_argument("--steps", type=int, required=True, help="количество прямоугольников")

    fill = commands.add_parser("fill", help="создать случайный массив")
    fill.add_argument("-c", "--count", type=int, required=True, help="число элементов")
    fill.add_argument("--min", type=int, default=arrays.MIN_VALUE, help="нижняя граница")
    fill.add_argument("--max", type=int, default=arrays.MAX_VALUE, help="верхняя граница")
    fill.add_argument("--seed", type=int, help="начальное значение генератора")
    fill.add_argument("-o", "--output", help="файл результата")

    sort = commands.add_parser("sort", help="отсортировать массив")
    sort.add_argument("-m", "--method", choices=METHODS, required=True, help="метод сортировки")
    sort.add_argument("--order", choices=["asc", "desc"], default="asc", help="направление сортировки")
    sort.add_argument("-i", "--input", help="файл с массивом")
    sort.add_argument("-o", "--output", help="файл результата")

    search = commands.add_parser("search", help="найти число в упорядоченном массиве")
    search.add_argument("-v", "--value", type=int, required=True, help="искомое число")
    search.add_argument("-i", "--input", help="файл с массивом")

    select = commands.add_parser("select", help="найти k-е наименьшее значение")
    select.add_argument("-k", "--rank", type=int, required=True, help="номер позиции от 1")
    select.add_argument("-i", "--input", help="файл с массивом")
    select.add_argument("--seed", type=int, help="начальное значение генератора")

    shuffle = commands.add_parser("shuffle", help="перемешать массив")
    shuffle.add_argument("-i", "--input", help="файл с массивом")
    shuffle.add_argument("--seed", type=int, help="начальное значение генератора")
    shuffle.add_argument("-o", "--output", help="файл результата")

    return parser
