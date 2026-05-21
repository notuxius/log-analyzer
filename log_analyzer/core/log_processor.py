from log_analyzer.core.protocols import Filter, Formatter, Loader, Summarizer


class LogProcessor:

    def __init__(
        self,
        loader: Loader,
        log_filter: Filter,
        summarizer: Summarizer,
        formatter: Formatter,
    ) -> None:
        self.loader = loader
        self.filter = log_filter
        self.summarizer = summarizer
        self.formatter = formatter

    def process(self) -> str:
        entries = (entry for entry in self.loader.load() if self.filter.matches(entry))
        summary = self.summarizer.summarize(entries)
        return self.formatter.format(summary)
