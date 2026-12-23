"""Массивы целых чисел: константы, проверки, генерация, поиск."""
import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def check_count(count):
    """Проверить количество элементов."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


def check_values(values):
    """Проверить количество и диапазон значений массива."""
    if len(values) == 0:
        raise ValueError("массив пуст")
    check_count(len(values))
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"значение вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def check_bounds(low, high):
    """Проверить границы значений для генерации."""
    if not (MIN_VALUE <= low <= MAX_VALUE and MIN_VALUE <= high <= MAX_VALUE):
        raise ValueError(f"границы вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if low > high:
        raise ValueError("min больше max")


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Список из count случайных целых чисел от low до high включительно."""
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def is_ascending(values):
    """True, если каждый элемент не больше следующего."""
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            return False
    return True


def binary_search(values, target):
    """Индекс target в упорядоченном по возрастанию списке или None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None


def shuffle(values, seed=None):
    """Перемешать список на месте алгоритмом Фишера–Йетса."""
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]
