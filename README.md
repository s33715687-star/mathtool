# mathtool

Консольное приложение на Python (лабораторные работы 1–5). Нужен Python 3.12
или новее, сторонние библиотеки не требуются. Запускать из каталога репозитория.

## Команды

```
python mathtool.py --help
python mathtool.py solve -a 1 -b -3 -c 2
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --eps 0.0001
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
python mathtool.py fill -c 20 --min -10 --max 10 --seed 1 -o small.txt
python mathtool.py sort -m counting -i small.txt -o sorted.txt
python mathtool.py search -v 5 -i sorted.txt
python mathtool.py select -k 4 -i selection.txt --seed 1
python mathtool.py shuffle -i selection.txt --seed 1 -o shuffled.txt
```

Методы сортировки: bubble, selection, insertion, counting, quick, merge, heap.

## Тесты

```
python -m unittest discover -s tests -v
```

Проверки команд и таблицы времени — в `tests.txt`.
Повторить замеры на своём компьютере: `python benchmark.py`.

## Структура

| Файл | Назначение |
|---|---|
| `mathtool.py` | точка входа, обработчики команд, ввод-вывод |
| `cli.py` | разбор параметров командной строки |
| `calc/equation.py` | решение уравнения |
| `calc/stats.py` | показатели последовательности |
| `calc/series.py` | суммы рядов |
| `calc/integration.py` | численное интегрирование |
| `calc/arrays.py` | генерация, проверки, двоичный поиск, перемешивание |
| `calc/sorting.py` | семь сортировок |
| `calc/selection.py` | порядковая статистика |
| `main.py` | первая программа из работы 1 |
