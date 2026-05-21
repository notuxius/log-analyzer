from log_analyzer.core.log_summarizer import (
    LogSummarizer,
)
from log_analyzer.models.log_models import LogEntry, LogLevel


def test_log_summarizer_returns_expected_summary():
    entries: list[LogEntry] = [
        LogEntry(
            timestamp="2026-04-10 10:00:00",
            level=LogLevel.DEBUG,
            message="Application initialized",
        ),
        LogEntry(
            timestamp="2026-04-10 10:00:00",
            level=LogLevel.INFO,
            message="Application started",
        ),
        LogEntry(
            timestamp="2026-04-10 10:01:00",
            level=LogLevel.WARNING,
            message="Something went wrong",
        ),
        LogEntry(
            timestamp="2026-04-10 10:02:00",
            level=LogLevel.ERROR,
            message="Something failed",
        ),
    ]

    summary = LogSummarizer().summarize(entries)

    assert summary == {
        "total_lines": 4,
        "debug_count": 1,
        "info_count": 1,
        "warning_count": 1,
        "error_count": 1,
        "error_messages": ["Something failed"],
    }
