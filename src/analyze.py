"""Расчёт статистики по данным."""


def basic_stats(data, column):
    """Возвращает среднее, минимум, максимум и количество по столбцу.

    При отсутствии столбца поднимает KeyError.
    """
    if column not in data.columns:
        raise KeyError(f"Столбец не найден: {column}")
    values = data[column]
    return {
        "mean": float(values.mean()),
        "min": float(values.min()),
        "max": float(values.max()),
        "count": int(values.count()),
    }


def calc_median(data, column):
    """Возвращает медиану по столбцу.

    При отсутствии столбца поднимает KeyError.
    """
    if column not in data.columns:
        raise KeyError(f"Столбец не найден: {column}")
    return float(data[column].median()) 