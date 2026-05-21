from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from log_analyzer.exceptions import UnsupportedFormatError
from log_analyzer.formatters import FormatterFactory
from log_analyzer.models.log_models import LogLevel


@dataclass
class AppConfig:
    input_path: Path
    output_path: Path
    format_type: str
    min_log_level: LogLevel | None = None

    def __post_init__(self) -> None:
        self.input_path = Path(self.input_path)
        self.output_path = Path(self.output_path)
        self.format_type = self.format_type.lower()

        if self.format_type not in FormatterFactory.FORMATTER_REGISTRY:
            raise UnsupportedFormatError(f"Unsupported format: {self.format_type}")

        if not self.output_path.suffix:
            self.output_path = self.output_path.with_suffix(f".{self.format_type}")
