"""Решение уравнения A*x^2 + B*x + C = 0."""
import math

MAX_VALUE = 10000


def check_coefficients(coefficients):
    """Проверить словарь {имя: значение}; при недопустимых данных — ValueError."""
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")
    if coefficients["A"] == 0 and coefficients["B"] == 0:
        raise ValueError("это не уравнение, неизвестное отсутствует")


def solve(a, b, c):
    """Вернуть кортеж (вид уравнения, дискриминант или None, список корней)."""
    # "+ 0.0" превращает отрицательный ноль в обычный
    if a == 0:
        return "линейное", None, [-c / b + 0.0]
    d = b * b - 4 * a * c
    if d > 0:
        root = math.sqrt(d)
        return "квадратное", d, [(-b + root) / (2 * a) + 0.0,
                                 (-b - root) / (2 * a) + 0.0]
    if d == 0:
        return "квадратное", d, [-b / (2 * a) + 0.0]
    return "квадратное", d, []
