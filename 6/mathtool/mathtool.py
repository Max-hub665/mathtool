import math
import sys
import time

from cli import make_parser
from calc import arrays, equation, integration, series, stats
from calc.sorting import METHODS
from calc.selection import statistic


def handle_solve(args):
    a, b, c = args.a, args.b, args.c
    if a is None and b is None and c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом") from None
        except EOFError:
            raise ValueError("ввод завершён до получения всех коэффициентов") from None
    elif a is None or b is None or c is None:
        raise ValueError("укажите все три коэффициента либо ни одного")

    kind, d, roots = equation.solve(a, b, c)
    print(f"Уравнение {kind}")
    if d is not None:
        print(f"Дискриминант: {d}")
    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")
    return 0


def read_numbers(lines, stop_at_blank=False):
    numbers = []
    for line in lines:
        if stop_at_blank and not line.strip():
            break
        for word in line.split():
            try:
                number = float(word)
            except ValueError:
                raise ValueError(f"{word} не является числом") from None
            if not math.isfinite(number):
                raise ValueError("допустимы только конечные числа")
            if abs(number) > stats.MAX_ABS:
                raise ValueError("число вне допустимого диапазона")
            numbers.append(number)
            if len(numbers) > stats.MAX_COUNT:
                raise ValueError(f"чисел должно быть не больше {stats.MAX_COUNT}")
    if not numbers:
        raise ValueError("последовательность пуста")
    return numbers


def handle_stats(args):
    if args.input is None:
        numbers = read_numbers(sys.stdin, stop_at_blank=sys.stdin.isatty())
    else:
        try:
            with open(args.input, encoding="utf-8-sig") as file:
                numbers = read_numbers(file)
        except OSError:
            raise ValueError("файл не открывается") from None

    for label, function, number_format in stats.INDICATORS:
        value = function(numbers)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{number_format}}")
    return 0


def handle_series(args):
    if args.terms is not None:
        if not 1 <= args.terms <= series.MAX_TERMS:
            raise ValueError("количество слагаемых вне диапазона")
    elif not math.isfinite(args.eps) or not 0 < args.eps <= series.MAX_EPS:
        raise ValueError("точность вне диапазона")

    function, formula = series.FORMULAS[args.func]
    result, count = series.sum_series(function, args.terms, args.eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.4f}")
    return 0


def handle_integrate(args):
    if not 1 <= args.steps <= integration.MAX_STEPS:
        raise ValueError("количество шагов вне диапазона")
    if not math.isfinite(args.start) or not math.isfinite(args.end):
        raise ValueError("пределы должны быть конечными")
    if args.start >= args.end:
        raise ValueError("начальный предел не меньше конечного")

    function, formula, low, high, closed = integration.FORMULAS[args.func]
    if closed:
        inside = low <= args.start < args.end <= high
    else:
        inside = low < args.start < args.end < high
    if not inside:
        raise ValueError("предел вне промежутка")

    result = integration.integrate(function, args.start, args.end, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


def read_array(path):
    """Прочитать целые числа из файла или со стандартного ввода."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as file:
            text = file.read()
    else:
        if sys.stdin.isatty():
            print("Введите числа, затем пустую строку.", file=sys.stderr)
        lines = []
        for line in sys.stdin:
            if not line.strip():
                break
            lines.append(line)
        text = " ".join(lines)

    values = []
    for word in text.replace(",", " ").split():
        try:
            value = int(word)
        except ValueError:
            raise ValueError(f"{word} не является целым числом") from None
        if not arrays.MIN_VALUE <= value <= arrays.MAX_VALUE:
            raise ValueError(f"элемент вне диапазона {arrays.MIN_VALUE}..{arrays.MAX_VALUE}")
        values.append(value)
    check_count(len(values))
    return values


def write_array(values, path):
    """Напечатать массив или записать его одной строкой."""
    text = " ".join(str(value) for value in values)
    if path is None:
        print(text)
    else:
        with open(path, "w", encoding="utf-8") as file:
            file.write(text + "\n")
        print(f"Записано элементов: {len(values)} в файл {path}")


def check_count(count):
    if not 1 <= count <= arrays.MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{arrays.MAX_COUNT}")


def measure(name, operation, *parameters):
    """Измерить только вычисления."""
    started = time.perf_counter()
    result = operation(*parameters)
    seconds = time.perf_counter() - started
    print(f"Время операции {name}: {seconds:.6f} с", file=sys.stderr)
    return result


def handle_fill(args):
    check_count(args.count)
    if not arrays.MIN_VALUE <= args.min <= args.max <= arrays.MAX_VALUE:
        raise ValueError(f"неверные границы, допустимо {arrays.MIN_VALUE}..{arrays.MAX_VALUE}")
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)
    return 0


def handle_sort(args):
    values = read_array(args.input)
    method = METHODS[args.method]
    descending = args.order == "desc"
    measure(f"sort ({args.method})", method, values, descending)
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"искомое число вне диапазона {-arrays.MAX_SEARCH}..{arrays.MAX_SEARCH}")
    values = read_array(args.input)
    if not arrays.is_ascending(values):
        raise ValueError("массив не упорядочен по возрастанию")
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.", file=sys.stderr)
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def handle_select(args):
    values = read_array(args.input)
    result = statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {result}")
    return 0


def handle_shuffle(args):
    values = read_array(args.input)
    arrays.shuffle(values, args.seed)
    write_array(values, args.output)
    print("Массив перемешан.")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}


def main(argv):
    parser = make_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
