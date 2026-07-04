"""Тесты модуля расчёта статистики."""
import pandas as pd
import pytest

from src.analyze import basic_stats


def test_basic_stats_simple():
    data = pd.DataFrame({"x": [2, 4, 6]})
    r = basic_stats(data, "x")
    assert r["mean"] == 4
    assert r["min"] == 2
    assert r["max"] == 6
    assert r["count"] == 3


def test_basic_stats_missing_column():
    data = pd.DataFrame({"x": [1, 2]})
    with pytest.raises(KeyError):
        basic_stats(data, "y")
