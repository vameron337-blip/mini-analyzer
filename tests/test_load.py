"""Тесты модуля загрузки и очистки данных."""
import pandas as pd

from src.load import clean


def test_clean_removes_nan():
    data = pd.DataFrame({"x": [1.0, None, 3.0]})
    result = clean(data)
    assert len(result) == 2
    assert result["x"].tolist() == [1.0, 3.0]


def test_clean_resets_index():
    data = pd.DataFrame({"x": [1.0, None, 3.0]})
    result = clean(data)
    assert list(result.index) == [0, 1]
