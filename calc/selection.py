"""Поиск k-й порядковой статистики (quickselect) с разбиением Ломуто."""
import random


def partition(values, left, right, rng):
    """Разбить values[left..right] вокруг случайного опорного элемента.

    Возвращает окончательную позицию опорного: слева значения не больше его,
    справа — строго больше.
    """
    q = rng.randint(left, right)
    values[q], values[right] = values[right], values[q]
    pivot = values[right]
    i = left
    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]
    return i


def statistic(values, k, seed=None):
    """Значение, стоящее на месте k (с 1) после сортировки по возрастанию.

    Порядок элементов values меняется.
    """
    if not isinstance(k, int) or isinstance(k, bool) or not 1 <= k <= len(values):
        raise ValueError(f"номер статистики должен быть целым числом от 1 до {len(values)}")
    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]
