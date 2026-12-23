"""Замеры времени сортировок: три запуска mathtool на каждый метод и размер.

Запуск из корня репозитория: python benchmark.py
"""
import re
import subprocess
import sys

from calc.sorting import METHODS

SIZES = [1000, 3000, 10000]
RUNS = 3


def run(*args):
    """Запустить mathtool и вернуть его stderr."""
    command = [sys.executable, "mathtool.py", *args]
    return subprocess.run(command, check=True, capture_output=True).stderr.decode(
        errors="replace")


def main():
    """Создать данные, выполнить замеры и напечатать таблицу."""
    print("| Количество | Метод | t1 | t2 | t3 | Среднее |")
    print("|---|---|---|---|---|---|")
    for size in SIZES:
        data = f"data_{size}.txt"
        run("fill", "-c", str(size), "--seed", "1", "-o", data)
        results = set()
        for method in METHODS:
            output = f"result_{method}.txt"
            times = []
            for _ in range(RUNS):
                log = run("sort", "-m", method, "-i", data, "-o", output)
                times.append(float(re.search(r"(\d+\.\d+)", log).group(1)))
            with open(output, encoding="utf-8") as handle:
                results.add(handle.read())
            cells = " | ".join(f"{t:.6f}" for t in times)
            print(f"| {size} | {method} | {cells} | {sum(times) / RUNS:.6f} |")
        if len(results) != 1:
            sys.exit(f"Результаты методов для {size} элементов различаются")


if __name__ == "__main__":
    main()
