"""mathtool — решение уравнений вида A*x^2 + B*x + C = 0."""
import math
import sys

MAX_VALUE = 10000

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
if abs(a) > MAX_VALUE or abs(b) > MAX_VALUE or abs(c) > MAX_VALUE:
    print("ОШИБКА: значение вне допустимого диапазона", file=sys.stderr)
    sys.exit(1)

# 4. Решение уравнения и вывод результата
if a == 0:
    if b != 0:
        print("Уравнение линейное")
        x = -c / b + 0.0  # + 0.0 убирает "-0.000"
        print(f"x = {x:.3f}")
    else:
        print("ОШИБКА: это не уравнение, неизвестное отсутствует", file=sys.stderr)
        sys.exit(1)
else:
    print("Уравнение квадратное")
    d = b * b - 4 * a * c
    print(f"Дискриминант: {d}")
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a) + 0.0
        x2 = (-b - math.sqrt(d)) / (2 * a) + 0.0
        print(f"x1 = {x1:.3f}")
        print(f"x2 = {x2:.3f}")
    elif d == 0:
        x = -b / (2 * a) + 0.0
        print(f"x = {x:.3f}")
    else:
        print("Действительных корней нет")
