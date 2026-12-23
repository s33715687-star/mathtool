"""Точка входа mathtool: выбор команды и весь ввод-вывод."""
import sys

from calc import equation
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


HANDLERS = {
    "solve": handle_solve,
}


def main(argv):
    """Разобрать параметры, выполнить команду и вернуть код завершения."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    handler = HANDLERS.get(args.command)
    if handler is None:
        print("ОШИБКА: команда пока не реализована", file=sys.stderr)
        return 1
    try:
        return handler(args)
    except UnicodeDecodeError:
        print("ОШИБКА: данные должны быть в кодировке UTF-8", file=sys.stderr)
    except ValueError as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
    except OSError as error:
        print(f"ОШИБКА: файл не открывается: {error.filename}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
