"""Разбор параметров командной строки."""
import argparse

from calc.integration import FUNCTIONS
from calc.series import FORMULAS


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

    return parser
