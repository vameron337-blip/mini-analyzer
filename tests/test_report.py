"""Тесты модуля вывода результатов."""
import os

import pandas as pd

from src.report import make_plot, text_report


def test_text_report_contains_values():
    stats = {"mean": 4.0, "min": 2.0, "max": 6.0, "count": 3}
    report = text_report(stats, "x")
    assert "среднее: 4.00" in report
    assert "количество значений: 3" in report


def test_make_plot_creates_file(tmp_path):
    data = pd.DataFrame({"x": [1, 2, 3, 4]})
    out = tmp_path / "plot.png"
    result = make_plot(data, "x", str(out))
    assert os.path.exists(result)
