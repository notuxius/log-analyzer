# Log Analyzer

A modular Python CLI application for analyzing log files and generating formatted reports.

The project demonstrates modern Python development practices including:
- dependency injection
- protocol-oriented architecture
- dataclass models
- streaming file processing
- structured logging
- unit and integration testing
- type checking and linting

---

# Features

- Parse log files using regex-based parsing
- Generate TXT, JSON, CSV, or HTML reports
- Read plain text and `.gz` compressed log files
- Real-time log monitoring with `--follow`
- Initial async log streaming support
- Rich terminal UI for console report output
- Stream log files lazily using iterators
- Detect malformed log entries
- Validate log levels
- Support DEBUG, INFO, WARNING, and ERROR levels
- Configurable CLI interface
- JSON configuration support
- Structured logging
- Dependency injection with protocols
- Fully tested architecture
- 100% test coverage

---

# Architecture

The application is separated into focused components:

```text
LogLoader
    Reads log files lazily line-by-line

LogParser
    Parses raw log lines into LogEntry objects

LogSummarizer
    Aggregates log statistics and error messages

Formatter
    Generates report output (TXT, JSON, CSV, HTML)

ReportSaver
    Saves reports to disk

AppContainer
    Wires application dependencies together
```

The project follows:
- Single Responsibility Principle (SRP)
- Dependency Injection (DI)
- Protocol-oriented design

---

# Project Structure

```text
log_analyzer/
├── config.py
├── config_loader.py
├── constants.py
├── container.py
├── exceptions.py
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

tests/
├── fakes/
├── test_config.py
├── test_config_loader.py
├── test_container.py
├── test_formatter.py
├── test_loader.py
├── test_logger.py
├── test_main.py
├── test_parser.py
├── test_processor.py
├── test_saver.py
└── test_summarizer.py
```

---

# Installation

Clone the repository:

```bash
git clone <repository-url>
cd log_analyzer-project
```

Install dependencies using uv:

```bash
uv sync
```

---

# Usage

## Analyze a log file

```bash
uv run log-analyzer --input logs/sample.txt
```

## Generate JSON report

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --format json
```

## Generate CSV report

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --format csv
```

## Generate HTML report

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --format html
```

## Print report to console

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --print-report
```

## Watch log file in real time

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --follow
```

## Read compressed `.gz` logs

```bash
uv run log-analyzer \
    --input logs/sample.txt.gz
```

## Use configuration file

```bash
uv run log-analyzer --config config.json
```

## Enable debug logging

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --verbose
```

## Suppress informational logs

```bash
uv run log-analyzer \
    --input logs/sample.txt \
    --quiet
```

---

# Example Input

```text
2026-04-10 09:59:59 DEBUG Initializing application
2026-04-10 10:00:00 INFO Application started
2026-04-10 10:01:00 WARNING High memory usage
2026-04-10 10:02:00 ERROR Database connection failed
```

---

# Example TXT Output

```text
Total lines: 4
DEBUG: 1
INFO: 1
WARNING: 1
ERROR: 1
Error messages:
- Database connection failed
```

---

# Example CSV Output

```csv
metric,value
total_lines,4
debug_count,1
info_count,1
warning_count,1
error_count,1
error_messages,Database connection failed
```

---

# Example HTML Output

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Log Report</title>
</head>
<body>
    <h1>Log Report</h1>
    <ul>
        <li>Total lines: 4</li>
        <li>DEBUG: 1</li>
        <li>INFO: 1</li>
        <li>WARNING: 1</li>
        <li>ERROR: 1</li>
    </ul>

    <h2>Error messages</h2>

    <ul>
        <li>Database connection failed</li>
    </ul>
</body>
</html>
```

---

# Running Tests

Run all tests:

```bash
uv run pytest -v
```

Run tests with coverage:

```bash
uv run pytest -v --cov=log_analyzer --cov-report=term-missing
```

---

# Code Quality

Linting:

```bash
uv run ruff check . --fix
```

Formatting:

```bash
uv run black .
```

---

# Technologies Used

- Python 3.11+
- pytest
- pytest-cov
- Ruff
- Black
- Rich
- uv

---

# Future Improvements

Possible future enhancements:

- Async log processing
- Multi-file log aggregation
- Live summary dashboard
- Advanced Rich terminal widgets
- Plugin auto-reload support
- Remote log streaming
- Web UI dashboard
- Database-backed report storage
- Log filtering by level/date
- Export reports to PDF
- Alerting and notification system
- Docker support