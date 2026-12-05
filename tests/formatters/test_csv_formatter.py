from log_analyzer.formatters import (
    CsvFormatter,
)
from log_analyzer.models.log_models import LogSummary


def test_csv_formatter_returns_csv_report() -> None:
    summary: LogSummary = {
        "total_lines": 3,
        "debug_count": 1,
        "info_count": 1,
        "warning_count": 0,
        "error_count": 1,
        "error_messages": ["Something failed"],
    }

    report = CsvFormatter().format(summary)

    assert "metric,value" in report
    assert "total_lines,3" in report
    assert "debug_count,1" in report
    assert "error_messages,Something failed" in report

    summary["error_messages"] = ["  =10"]
    assert "error_messages,'  =10" in CsvFormatter().format(summary)
