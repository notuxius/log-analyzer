from log_analyzer.models.log_models import LogEntry, LogLevel


class LogFilter:
    LEVEL_PRIORITY = {
        LogLevel.DEBUG: 10,
        LogLevel.INFO: 20,
        LogLevel.WARNING: 30,
        LogLevel.ERROR: 40,
    }

    def __init__(
        self,
        min_log_level: str | None = None,
    ) -> None:
        self.min_log_level = LogLevel(min_log_level) if min_log_level else None

    def matches(self, entry: LogEntry) -> bool:
        if self.min_log_level is None:
            return True

        return (
            self.LEVEL_PRIORITY[entry.level] >= self.LEVEL_PRIORITY[self.min_log_level]
        )
