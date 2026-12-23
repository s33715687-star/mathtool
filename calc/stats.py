"""Показатели числовой последовательности."""
import math

MAX_COUNT = 20
MAX_ABS = 10000


def check_values(values):
    """Проверить последовательность; при недопустимых данных — ValueError."""
    if len(values) == 0:
        raise ValueError("последовательность пуста")
    if len(values) > MAX_COUNT:
        raise ValueError(f"чисел больше {MAX_COUNT}")
    for value in values:
        if not math.isfinite(value):
            raise ValueError("значение не является конечным числом")
        if abs(value) > MAX_ABS:
            raise ValueError("значение вне допустимого диапазона")


def count(values):
    """Количество чисел."""
    return len(values)


def total(values):
    """Сумма чисел."""
    result = 0
    for value in values:
        result += value
    return result


def mean(values):
    """Среднее арифметическое."""
    return total(values) / len(values)


def sum_of_squares(values):
    """Сумма квадратов."""
    result = 0
    for value in values:
        result += value ** 2
    return result


def quadratic_mean(values):
    """Среднее квадратическое."""
    return math.sqrt(sum_of_squares(values) / len(values))


def sum_of_square_deviations(values):
    """Сумма квадратов отклонений от среднего."""
    average = mean(values)
    result = 0
    for value in values:
        result += (value - average) ** 2
    return result


def variance(values):
    """Дисперсия (деление на N)."""
    return sum_of_square_deviations(values) / len(values)


def deviation(values):
    """СКО: корень из дисперсии."""
    return math.sqrt(variance(values))


def sample_deviation(values):
    """Стандартное отклонение (деление на N - 1) или None для одного числа."""
    if len(values) < 2:
        return None
    return math.sqrt(sum_of_square_deviations(values) / (len(values) - 1))


def minimum(values):
    """Наименьшее число."""
    result = values[0]
    for value in values:
        if value < result:
            result = value
    return result


def maximum(values):
    """Наибольшее число."""
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result


def count_positive(values):
    """Количество положительных чисел."""
    result = 0
    for value in values:
        if value > 0:
            result += 1
    return result


def count_negative(values):
    """Количество отрицательных чисел."""
    result = 0
    for value in values:
        if value < 0:
            result += 1
    return result


# (подпись, функция, формат вывода) — в порядке печати
REPORT = [
    ("Количество", count, "d"),
    ("Сумма", total, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_of_squares, ".3f"),
    ("Ср. кв.", quadratic_mean, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", deviation, ".3f"),
    ("Станд. откл.", sample_deviation, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", count_positive, "d"),
    ("Отрицательных", count_negative, "d"),
]
