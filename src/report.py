"""Вывод результатов: текстовый отчёт и график."""
import os

import matplotlib.pyplot as plt


def text_report(stats, column):
    """Формирует текстовый отчёт по словарю статистики."""
    return (
        f"Отчёт по столбцу '{column}':\n"
        f"  количество значений: {stats['count']}\n"
        f"  среднее: {stats['mean']:.2f}\n"
        f"  минимум: {stats['min']:.2f}\n"
        f"  максимум: {stats['max']:.2f}\n"
    )


def make_plot(data, column, out_path="output/distribution.png"):
    """Строит гистограмму распределения и сохраняет её в файл.

    Возвращает путь к сохранённому графику.
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.switch_backend("Agg")
    plt.figure()
    data[column].plot(kind="hist", bins=10, edgecolor="black")
    plt.title(f"Распределение: {column}")
    plt.xlabel(column)
    plt.ylabel("Частота")
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()
    return out_path
