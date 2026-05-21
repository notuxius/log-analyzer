from log_analyzer.core.log_processor import LogProcessor
from log_analyzer.core.log_summarizer import LogSummarizer
from log_analyzer.filters.log_filter import LogFilter
from log_analyzer.formatters import TextFormatter
from log_analyzer.loaders.log_loader import LogLoader
from tests.fakes.fake_formatter import FakeFormatter
from tests.fakes.fake_loader import FakeLoader


def test_log_processor_with_fakes() -> None:
    processor = LogProcessor(
        loader=FakeLoader(),
        log_filter=LogFilter(),
        summarizer=LogSummarizer(),
        formatter=FakeFormatter(),
    )

    result = processor.process()
    assert result == "Processed 1 entries"


def test_log_processor_returns_formatted_report(tmp_path):
    log_file = tmp_path / "log.txt"
    log_file.write_text(
        "\n".join(
            [
                "2026-04-10 10:00:00 INFO Application started",
                "2026-04-10 10:01:00 ERROR Something failed",
            ]
        ),
        encoding="utf-8",
    )

    processor = LogProcessor(
        loader=LogLoader(log_file),
        log_filter=LogFilter(),
        summarizer=LogSummarizer(),
        formatter=TextFormatter(),
    )

    report = processor.process()

    assert "Total lines: 2" in report
    assert "INFO: 1" in report
    assert "ERROR: 1" in report
    assert "- Something failed" in report


def test_log_processor_filters_entries_below_min_level(
    tmp_path,
) -> None:
    log_file = tmp_path / "log.txt"

    log_file.write_text(
        "\n".join(
            [
                "2026-04-10 10:00:00 DEBUG Debug message",
                "2026-04-10 10:01:00 INFO Info message",
                "2026-04-10 10:02:00 WARNING Warning message",
                "2026-04-10 10:03:00 ERROR Error message",
            ]
        ),
        encoding="utf-8",
    )

    processor = LogProcessor(
        loader=LogLoader(log_file),
        log_filter=LogFilter(min_log_level="WARNING"),
        summarizer=LogSummarizer(),
        formatter=TextFormatter(),
    )

    report = processor.process()

    assert "DEBUG: 0" in report
    assert "INFO: 0" in report
    assert "WARNING: 1" in report
    assert "ERROR: 1" in report
