"""Алгоритмы сортировки. Все функции изменяют список на месте."""
from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(a, b, descending):
    """True, если a и b стоят не в том порядке."""
    if descending:
        return a < b
    return a > b


def bubble(values, descending=False):
    """Сортировка пузырьком."""
    n = len(values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        # без обменов массив уже упорядочен
        if not swapped:
            break


METHODS = {
    "bubble": bubble,
}
