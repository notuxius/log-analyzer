from collections.abc import Iterator

from log_analyzer.models.log_models import LogEntry, LogLevel


class FakeLoader:
    def load(self) -> Iterator[LogEntry]:
        yield LogEntry(
            timestamp="2026-04-10 10:00:00",
            level=LogLevel.INFO,
            message="Application started",
        )
