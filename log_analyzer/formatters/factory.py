from importlib.metadata import entry_points

from log_analyzer.core.protocols import Formatter
from log_analyzer.exceptions import UnsupportedFormatError
from log_analyzer.formatters.csv_formatter import CsvFormatter
from log_analyzer.formatters.html_formatter import HtmlFormatter
from log_analyzer.formatters.json_formatter import JsonFormatter
from log_analyzer.formatters.text_formatter import TextFormatter


class FormatterFactory:
    FORMATTER_REGISTRY: dict[str, type[Formatter]] = {}

    @classmethod
    def register(
        cls,
        name: str,
        formatter_class: type[Formatter],
    ) -> None:
        cls.FORMATTER_REGISTRY[name.lower()] = formatter_class

    @classmethod
    def create(cls, format_type: str) -> Formatter:
        format_type = format_type.lower()

        try:
            formatter_class = cls.FORMATTER_REGISTRY[format_type]
        except KeyError as error:
            raise UnsupportedFormatError(
                f"Unsupported format: {format_type}"
            ) from error

        return formatter_class()


BUILTIN_FORMATTERS: dict[str, type[Formatter]] = {
    "txt": TextFormatter,
    "json": JsonFormatter,
    "csv": CsvFormatter,
    "html": HtmlFormatter,
}

for name, formatter_class in BUILTIN_FORMATTERS.items():
    FormatterFactory.register(name, formatter_class)


def load_external_formatters() -> None:
    discovered_formatters = entry_points(group="log_analyzer.formatters")

    for entry_point in discovered_formatters:
        formatter_class = entry_point.load()
        FormatterFactory.register(entry_point.name, formatter_class)


load_external_formatters()


def available_formats() -> tuple[str, ...]:
    return tuple(FormatterFactory.FORMATTER_REGISTRY)
