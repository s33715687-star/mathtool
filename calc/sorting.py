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


def selection(values, descending=False):
    """Сортировка выбором."""
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортировка вставками."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values, descending=False):
    """Сортировка подсчётом для значений MIN_VALUE..MAX_VALUE."""
    counters = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counters[value - MIN_VALUE] += 1
    numbers = range(len(counters))
    if descending:
        numbers = reversed(numbers)
    k = 0
    for number in numbers:
        for _ in range(counters[number]):
            values[k] = number + MIN_VALUE
            k += 1


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}
