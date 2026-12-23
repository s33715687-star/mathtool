"""Точка входа mathtool: выбор команды и весь ввод-вывод."""
import sys
import time

from calc import arrays, equation, integration, selection, series, sorting, stats
from cli import build_parser


def handle_solve(args):
    """Команда solve: получить коэффициенты, решить уравнение, вывести результат."""
    given = [args.a, args.b, args.c]
    if all(value is None for value in given):
        try:
            given = [int(input(f"Введите {name}: ")) for name in "ABC"]
        except (ValueError, EOFError):
            raise ValueError("коэффициент не является целым числом")
    elif None in given:
        raise ValueError("укажите все три коэффициента либо ни одного")

    a, b, c = given
    equation.check_coefficients({"A": a, "B": b, "C": c})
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


def read_numbers(source):
    """Прочитать вещественные числа из открытого потока."""
    values = []
    for line in source:
        for word in line.lstrip("\ufeff").split():
            try:
                values.append(float(word))
            except ValueError:
                raise ValueError(f"{word} не является числом")
    return values


def handle_stats(args):
    """Команда stats: прочитать числа и вывести показатели."""
    if args.input is not None:
        with open(args.input, encoding="utf-8-sig") as handle:
            values = read_numbers(handle)
    else:
        values = read_numbers(sys.stdin)
    stats.check_values(values)
    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")
    return 0


def handle_series(args):
    """Команда series: проверить параметры, вывести формулу и сумму ряда."""
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        series.check_terms(args.terms)
        count = args.terms
        result = series.sum_by_terms(term, count)
    else:
        series.check_eps(args.eps)
        result, count = series.sum_by_eps(term, args.eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")
    return 0


def handle_integrate(args):
    """Команда integrate: проверить параметры, вывести формулу и интеграл."""
    integration.check_parameters(args.func, args.start, args.end, args.steps)
    function, formula = integration.FUNCTIONS[args.func][:2]
    result = integration.integral(function, args.start, args.end, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


def read_array(path):
    """Прочитать массив из файла или с клавиатуры и проверить его."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as handle:
            text = handle.read()
    else:
        print("Введите числа, пустая строка — конец ввода:", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input().lstrip("\ufeff")
            except EOFError:
                break
            if line.strip() == "":
                break
            lines.append(line)
        text = " ".join(lines)

    values = []
    for word in text.replace(",", " ").split():
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом")
    arrays.check_values(values)
    return values


def format_array(values):
    """Строка с числами через пробел."""
    return " ".join(str(x) for x in values)


def write_array(values, path):
    """Вывести массив на экран или записать в файл."""
    if path is None:
        print(format_array(values))
        return
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(format_array(values) + "\n")
    print(f"Записано элементов: {len(values)} в файл {path}")


def measure(title, operation, parameters):
    """Выполнить операцию, вывести время в stderr и вернуть результат."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {title}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_fill(args):
    """Команда fill: проверить параметры, создать и вывести массив."""
    arrays.check_count(args.count)
    arrays.check_bounds(args.min, args.max)
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)
    return 0


def handle_sort(args):
    """Команда sort: прочитать, отсортировать и вывести массив."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"
    measure(f"sort ({args.method})", method, [values, descending])
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Команда search: двоичный поиск значения."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"искомое значение вне диапазона -{arrays.MAX_SEARCH}..{arrays.MAX_SEARCH}")
    values = read_array(args.input)
    if not arrays.is_ascending(values):
        raise ValueError("массив не упорядочен по возрастанию")
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def handle_select(args):
    """Команда select: вывести k-ю порядковую статистику."""
    values = read_array(args.input)
    value = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {value}")
    return 0


def handle_shuffle(args):
    """Команда shuffle: перемешать массив и вывести его."""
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
    """Разобрать параметры, выполнить команду и вернуть код завершения."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        return HANDLERS[args.command](args)
    except UnicodeDecodeError:
        print("ОШИБКА: данные должны быть в кодировке UTF-8", file=sys.stderr)
    except ValueError as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
    except OSError as error:
        print(f"ОШИБКА: файл не открывается: {error.filename}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
