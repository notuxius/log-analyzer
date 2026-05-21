import json

from log_analyzer.models.log_models import LogSummary


class JsonFormatter:
    def format(self, summary: LogSummary) -> str:
        return json.dumps(summary, indent=2)
