"""Алгоритмы сортировки. Все функции изменяют список на месте."""
from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(a, b, descending):
    """True, если a и b стоят не в том порядке."""
    if descending:
        return a < b
    return a > b


def before(a, b, descending):
    """True, если a должно стоять строго раньше b."""
    return out_of_order(b, a, descending)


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


def quick(values, descending=False):
    """Быстрая сортировка Хоара."""
    _quick_range(values, 0, len(values) - 1, descending)


def _quick_range(values, left, right, descending):
    """Упорядочить часть values[left..right].

    Рекурсия идёт только в меньшую часть, большая обрабатывается в цикле,
    поэтому глубина стека не превышает O(log n).
    """
    while left < right:
        pivot = values[(left + right) // 2]
        i = left
        j = right
        while i <= j:
            while before(values[i], pivot, descending):
                i += 1
            while before(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1
        if j - left < right - i:
            _quick_range(values, left, j, descending)
            left = i
        else:
            _quick_range(values, i, right, descending)
            right = j


def merge(values, descending=False):
    """Сортировка слиянием."""
    _merge_range(values, 0, len(values) - 1, descending)


def _merge_range(values, left, right, descending):
    """Упорядочить часть values[left..right] слиянием."""
    if left >= right:
        return
    middle = (left + right) // 2
    _merge_range(values, left, middle, descending)
    _merge_range(values, middle + 1, right, descending)
    _merge_parts(values, left, middle, right, descending)


def _merge_parts(values, left, middle, right, descending):
    """Слить упорядоченные части left..middle и middle+1..right."""
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        # при равенстве берётся элемент левой части
        if before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    result.extend(values[i:middle + 1])
    result.extend(values[j:right + 1])
    values[left:right + 1] = result


def heap(values, descending=False):
    """Пирамидальная сортировка."""
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(values, i, n, descending)
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        _sift_down(values, 0, end, descending)


def _sift_down(values, i, size, descending):
    """Просеять элемент i вниз по куче из size элементов."""
    while True:
        chosen = i
        for child in (2 * i + 1, 2 * i + 2):
            if child < size and before(values[chosen], values[child], descending):
                chosen = child
        if chosen == i:
            return
        values[i], values[chosen] = values[chosen], values[i]
        i = chosen


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
    "merge": merge,
    "heap": heap,
}
