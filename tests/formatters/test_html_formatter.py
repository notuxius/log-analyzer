from log_analyzer.formatters import (
    HtmlFormatter,
)
from log_analyzer.models.log_models import LogSummary


def test_html_formatter_returns_html_report() -> None:
    summary: LogSummary = {
        "total_lines": 3,
        "debug_count": 1,
        "info_count": 1,
        "warning_count": 0,
        "error_count": 1,
        "error_messages": ["Something failed", "Expected <file> & name"],
    }

    report = HtmlFormatter().format(summary)

    assert "<html>" in report
    assert "<h1>Log Report</h1>" in report
    assert "<li>DEBUG: 1</li>" in report
    assert "<li>Something failed</li>" in report
    assert "<li>Expected &lt;file&gt; &amp; name</li>" in report
