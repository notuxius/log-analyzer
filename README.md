# Log Analyzer

A modular Python CLI application for analyzing log files and generating formatted reports.

## Features

- Parse log files using regex-based parsing
- Generate TXT, JSON, CSV, or HTML reports
- Read plain text and `.gz` compressed log files
- Real-time log monitoring with `--follow`
- Initial async log streaming support
- Rich terminal UI for console report output
- Configurable log filtering with `--min-log-level`
- Plugin-based formatter system
- External formatter discovery using entry points
- Structured logging support
- Configurable CLI and JSON config input
- Extensible architecture using protocols and dependency injection
- More than 80% test coverage

## Technologies Used

- Python 3.11+
- pytest
- pytest-cov
- pytest-asyncio
- Ruff
- Black
- Rich
- uv

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd log_analyzer-project
```

Install dependencies:

```bash
uv sync
```

## Usage

### Analyze a log file

```bash
uv run log-analyzer \
    --input logs/sample.txt
```

### Generate JSON report

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --format json
```

### Generate HTML report

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --format html
```

### Filter by minimum log level

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --min-log-level WARNING
```

### Print report to console

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --print-report
```

### Watch log file in real time

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --follow
```

### Read compressed `.gz` logs

```bash
uv run log-analyzer \
    --input logs/sample.txt.gz
```

## Run tests

```bash
uv run pytest
```

## Run linting

```bash
uv run ruff check .
```

## Run formatting

```bash
uv run black .
```

## Project Structure

```text
log_analyzer/
├── cli.py
├── config.py
├── config_loader.py
├── console.py
├── constants.py
├── container.py
├── exceptions.py
├── filter.py
├── formatter.py
├── loader.py
├── logger.py
├── main.py
├── models.py
├── parser.py
├── processor.py
├── protocols.py
├── saver.py
└── summarizer.py
```

## Future Improvements

Possible future enhancements:

- Multi-file log aggregation
- Live summary dashboard
- Advanced Rich terminal widgets
- Plugin auto-reload support
- Remote log streaming
- Web UI dashboard
- Database-backed report storage
- Log filtering by date
- Export reports to PDF
- Alerting and notification system
- Docker support

## License

MIT

