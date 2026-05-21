import pytest

from log_analyzer.exceptions import (
    UnsupportedFormatError,
)
from log_analyzer.formatters import (
    CsvFormatter,
    FormatterFactory,
    HtmlFormatter,
    JsonFormatter,
    TextFormatter,
    available_formats,
)
from log_analyzer.models.log_models import LogSummary
from tests.fakes.fake_formatter import FakeFormatter


def test_formatter_factory_returns_text_formatter():
    formatter = FormatterFactory.create("txt")

    assert isinstance(formatter, TextFormatter)


def test_formatter_factory_returns_json_formatter():
    formatter = FormatterFactory.create("json")

    assert isinstance(formatter, JsonFormatter)


def test_formatter_factory_returns_csv_formatter() -> None:
    formatter = FormatterFactory.create("csv")

    assert isinstance(formatter, CsvFormatter)


def test_formatter_factory_returns_html_formatter() -> None:
    formatter = FormatterFactory.create("html")

    assert isinstance(formatter, HtmlFormatter)


def test_available_formats_includes_builtin_formatters() -> None:
    assert set(available_formats()) >= {"txt", "json", "csv", "html"}


def test_formatter_factory_registers_custom_formatter() -> None:
    FormatterFactory.register("fake", FakeFormatter)

    formatter = FormatterFactory.create("fake")

    summary: LogSummary = {
        "total_lines": 1,
        "debug_count": 0,
        "info_count": 1,
        "warning_count": 0,
        "error_count": 0,
        "error_messages": [],
    }

    assert formatter.format(summary) == "Processed 1 entries"


def test_formatter_factory_raises_for_unsupported_format():
    with pytest.raises(UnsupportedFormatError, match="Unsupported format"):
        FormatterFactory.create("xml")
