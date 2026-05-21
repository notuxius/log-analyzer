import argparse

from log_analyzer.core.constants import APP_NAME, APP_VERSION
from log_analyzer.formatters import available_formats
from log_analyzer.models.log_models import LogLevel


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Analyze logs and generate a report.")
    parser.add_argument(
        "--config",
        help="Path to JSON config file.",
    )
    parser.add_argument(
        "--input",
        default="logs/sample.txt",
        help="Path to input log file.",
    )
    parser.add_argument(
        "--follow", action="store_true", help="Watch the log file for new entries."
    )
    parser.add_argument(
        "--output",
        default="reports/log_report",
        help="Path to output report file.",
    )
    parser.add_argument(
        "--format",
        default="txt",
        choices=available_formats(),
        help=f"Output format: {', '.join(available_formats())}.",
    )
    parser.add_argument(
        "--log-level",
        default=LogLevel.INFO,
        type=LogLevel,
        choices=list(LogLevel),
        help="Logging level.",
    )
    parser.add_argument(
        "--min-log-level",
        type=LogLevel,
        choices=list(LogLevel),
        help="Filter logs below this severity level.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress informational logs.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose debug logging.",
    )
    parser.add_argument(
        "--print-report",
        action="store_true",
        help="Print report to console.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"{APP_NAME} {APP_VERSION}",
    )
    return parser.parse_args()


def resolve_log_level(args: argparse.Namespace) -> LogLevel:
    if args.quiet:
        return LogLevel.ERROR

    elif args.verbose:
        return LogLevel.DEBUG

    return args.log_level
