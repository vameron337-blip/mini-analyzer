"""Загрузка и очистка данных."""
import pandas as pd


def load_csv(path):
    """Читает CSV-файл и возвращает таблицу данных (DataFrame)."""
    return pd.read_csv(path)


def clean(data):
    """Удаляет строки с пропусками и сбрасывает индекс."""
    return data.dropna().reset_index(drop=True)
