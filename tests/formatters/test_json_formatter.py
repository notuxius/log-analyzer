import json

from log_analyzer.formatters import (
    JsonFormatter,
)
from log_analyzer.models.log_models import LogSummary


def test_json_formatter_returns_valid_json():
    summary: LogSummary = {
        "total_lines": 1,
        "debug_count": 1,
        "info_count": 1,
        "warning_count": 0,
        "error_count": 0,
        "error_messages": [],
    }

    report = JsonFormatter().format(summary)

    assert json.loads(report) == summary
