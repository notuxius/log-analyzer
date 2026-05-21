from log_analyzer.cli.args import parse_args
from log_analyzer.config.app_config import AppConfig
from log_analyzer.config.config_loader import ConfigLoader
from log_analyzer.core.app_container import AppContainer
from log_analyzer.exceptions import LogAnalyzerError
from log_analyzer.output.app_console import AppConsole
from log_analyzer.utils.app_logger import AppLogger


def main() -> int:
    args = parse_args()
    if args.quiet:
        log_level = "ERROR"
    elif args.verbose:
        log_level = "DEBUG"
    else:
        log_level = args.log_level

    logger = AppLogger(log_level)
    logger.debug("Starting log analysis")

    try:
        if args.config:
            config = ConfigLoader(args.config).load()
        else:
            config = AppConfig(
                input_path=args.input,
                output_path=args.output,
                format_type=args.format,
                min_log_level=args.min_log_level,
            )

        container = AppContainer(config, logger)

        if args.follow:
            logger.info("Watching log file: %s", config.input_path)

            for entry in container.create_loader().follow():
                print(f"{entry.timestamp} {entry.level} {entry.message}")

            return 0

        log_report, saved_path = container.run()

        if args.print_report:
            AppConsole().print_report(log_report)
            print()

        if not args.quiet:
            logger.info("Report saved to: %s", saved_path)

        return 0

    except LogAnalyzerError as error:
        logger.error("%s", error)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())  # pragma: no cover
