"""Разбор параметров командной строки."""
import argparse

from calc.arrays import MAX_VALUE, MIN_VALUE
from calc.integration import FUNCTIONS
from calc.series import FORMULAS
from calc.sorting import METHODS


def build_parser():
    """Создать и вернуть разборщик параметров."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command")

    def add_command(name, text):
        return commands.add_parser(name, help=text, description=text, allow_abbrev=False)

    solve = add_command("solve", "решение уравнения A*x^2 + B*x + C = 0")
    for letter in "abc":
        solve.add_argument(f"-{letter}", type=int,
                           help=f"коэффициент {letter.upper()} (целое, по модулю не более 10000)")

    stats = add_command("stats", "показатели последовательности чисел")
    stats.add_argument("--input", help="файл с числами (без него — стандартный ввод)")

    series = add_command("series", "сумма знакочередующегося ряда")
    series.add_argument("--func", required=True, choices=sorted(FORMULAS), help="имя ряда")
    stop = series.add_mutually_exclusive_group(required=True)
    stop.add_argument("--terms", type=int, help="количество слагаемых, 1..10000")
    stop.add_argument("--eps", type=float, help="точность, больше 0 и не более 0.0001")

    integrate = add_command("integrate", "интеграл методом левых прямоугольников")
    integrate.add_argument("--func", required=True, choices=sorted(FUNCTIONS), help="имя функции")
    integrate.add_argument("--from", dest="start", type=float, required=True, help="нижний предел")
    integrate.add_argument("--to", dest="end", type=float, required=True, help="верхний предел")
    integrate.add_argument("--steps", type=int, required=True, help="число шагов, 1..100000")

    fill = add_command("fill", "создать массив случайных целых чисел")
    fill.add_argument("-c", "--count", type=int, required=True, help="количество, 1..1000000")
    fill.add_argument("--min", type=int, default=MIN_VALUE, help="нижняя граница значений")
    fill.add_argument("--max", type=int, default=MAX_VALUE, help="верхняя граница значений")
    fill.add_argument("--seed", type=int, help="начальное значение генератора")
    fill.add_argument("-o", "--output", help="файл для массива")

    sort = add_command("sort", "отсортировать массив")
    sort.add_argument("-m", "--method", required=True, choices=list(METHODS), help="алгоритм")
    sort.add_argument("--order", choices=["asc", "desc"], default="asc", help="направление")
    sort.add_argument("-i", "--input", help="файл с массивом (без него — клавиатура)")
    sort.add_argument("-o", "--output", help="файл для результата")

    search = add_command("search", "двоичный поиск в массиве по возрастанию")
    search.add_argument("-v", "--value", type=int, required=True, help="искомое число")
    search.add_argument("-i", "--input", help="файл с массивом (без него — клавиатура)")

    select = add_command("select", "найти k-ю порядковую статистику")
    select.add_argument("-k", "--rank", type=int, required=True, help="номер статистики, с 1")
    select.add_argument("-i", "--input", help="файл с массивом (без него — клавиатура)")
    select.add_argument("--seed", type=int, help="начальное значение генератора")

    shuffle = add_command("shuffle", "перемешать массив")
    shuffle.add_argument("-i", "--input", help="файл с массивом (без него — клавиатура)")
    shuffle.add_argument("--seed", type=int, help="начальное значение генератора")
    shuffle.add_argument("-o", "--output", help="файл для результата")

    return parser
