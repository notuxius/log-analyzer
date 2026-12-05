import csv
from io import StringIO

from log_analyzer.models.log_models import LogSummary


class CsvFormatter:
    def format(self, summary: LogSummary) -> str:
        output = StringIO()
        writer = csv.writer(output)

        writer.writerow(["metric", "value"])
        writer.writerow(["total_lines", summary["total_lines"]])
        writer.writerow(["debug_count", summary["debug_count"]])
        writer.writerow(["info_count", summary["info_count"]])
        writer.writerow(["warning_count", summary["warning_count"]])
        writer.writerow(["error_count", summary["error_count"]])
        messages = "; ".join(summary["error_messages"])
        if messages.startswith(("\t", "\r", "\n")) or messages.lstrip().startswith(
            ("=", "+", "-", "@", "＝", "＋", "－", "＠")
        ):
            messages = "'" + messages
        writer.writerow(["error_messages", messages])

        return output.getvalue().strip()
