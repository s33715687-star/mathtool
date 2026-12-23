"""mathtool — решение уравнений вида A*x^2 + B*x + C = 0."""
import sys

from calc import equation

HELP = """mathtool — решение уравнений вида A*x^2 + B*x + C = 0

Использование:
  python mathtool.py                          вывод справки
  python mathtool.py --help                   вывод справки
  python mathtool.py solve                    ввод коэффициентов с клавиатуры
  python mathtool.py solve -a 1 -b -3 -c 2    решение с заданными коэффициентами

Коэффициенты A, B, C — целые числа, по модулю не превышающие 10000."""

# 1. Разбор параметров командной строки
args = sys.argv[1:]

if len(args) == 0 or args[0] == "--help":
    print(HELP)
    sys.exit(0)

if args[0] != "solve":
    print(f"ОШИБКА: неизвестная команда {args[0]}", file=sys.stderr)
    sys.exit(1)

if len(args) == 7:
    if args[1] != "-a" or args[3] != "-b" or args[5] != "-c":
        print("ОШИБКА: неизвестный параметр", file=sys.stderr)
        sys.exit(1)
elif len(args) != 1:
    print("ОШИБКА: неверный набор параметров", file=sys.stderr)
    sys.exit(1)

# 2. Получение и преобразование исходных данных
try:
    if len(args) == 1:
        a = int(input("Введите A: "))
        b = int(input("Введите B: "))
        c = int(input("Введите C: "))
    else:
        a = int(args[2])
        b = int(args[4])
        c = int(args[6])
except (ValueError, EOFError):
    print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
    sys.exit(1)

# 3. Проверка значений на соответствие ограничениям
try:
    equation.check_coefficients({"A": a, "B": b, "C": c})
except ValueError as error:
    print(f"ОШИБКА: {error}", file=sys.stderr)
    sys.exit(1)

# 4. Решение уравнения и вывод результата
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
