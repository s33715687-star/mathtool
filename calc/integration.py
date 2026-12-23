"""Численное интегрирование методом левых прямоугольников."""
import math

MAX_STEPS = 100000


def f_ratio(x):
    """F(x) = x / (x + 1)."""
    return x / (x + 1)


def f_root(x):
    """F(x) = sqrt(x^2 + 1)."""
    return math.sqrt(x * x + 1)


# имя: (функция, формула, нижняя граница, верхняя граница, открытый ли промежуток)
FUNCTIONS = {
    "ratio": (f_ratio, "F(x) = x / (x + 1)", 0, 20, False),
    "root": (f_root, "F(x) = sqrt(x^2 + 1)", -5, 5, True),
}


def check_parameters(name, start, end, steps):
    """Проверить пределы и число шагов для функции name."""
    _, _, low, high, is_open = FUNCTIONS[name]
    if not (math.isfinite(start) and math.isfinite(end)):
        raise ValueError("предел не является конечным числом")
    if start >= end:
        raise ValueError("начальный предел не меньше конечного")
    for value in (start, end):
        if is_open:
            outside = value <= low or value >= high
        else:
            outside = value < low or value > high
        if outside:
            raise ValueError("предел вне промежутка")
    if not 1 <= steps <= MAX_STEPS:
        raise ValueError("количество шагов вне диапазона")


def integral(function, start, end, steps):
    """Значение интеграла по методу левых прямоугольников."""
    dx = (end - start) / steps
    result = 0.0
    for i in range(steps):
        result += function(start + i * dx) * dx
    return result
