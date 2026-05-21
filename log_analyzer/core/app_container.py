from pathlib import Path

from log_analyzer.config.app_config import AppConfig
from log_analyzer.core.log_processor import LogProcessor
from log_analyzer.core.log_summarizer import LogSummarizer
from log_analyzer.core.protocols import Formatter, Saver
from log_analyzer.filters.log_filter import LogFilter
from log_analyzer.formatters import FormatterFactory
from log_analyzer.loaders.log_loader import LogLoader
from log_analyzer.output.report_saver import ReportSaver
from log_analyzer.utils.app_logger import AppLogger


class AppContainer:
    def __init__(self, config: AppConfig, logger: AppLogger) -> None:
        self.config = config
        self.logger = logger

    def create_loader(self) -> LogLoader:
        return LogLoader(self.config.input_path, logger=self.logger)

    def create_filter(self) -> LogFilter:
        return LogFilter(self.config.min_log_level)

    def create_summarizer(self) -> LogSummarizer:
        return LogSummarizer()

    def create_formatter(self) -> Formatter:
        return FormatterFactory.create(self.config.format_type)

    def create_saver(self) -> Saver:
        return ReportSaver(self.config.output_path)

    def create_processor(self) -> LogProcessor:
        return LogProcessor(
            loader=self.create_loader(),
            log_filter=self.create_filter(),
            summarizer=self.create_summarizer(),
            formatter=self.create_formatter(),
        )

    def run(self) -> tuple[str, Path]:
        processor = self.create_processor()
        report = processor.process()
        saver = self.create_saver()
        path = saver.save(report)
        return report, path
