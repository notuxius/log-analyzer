from importlib.metadata import version

APP_NAME = "log-analyzer"
APP_VERSION = version(APP_NAME)
LOG_LEVELS = {
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR",
}
