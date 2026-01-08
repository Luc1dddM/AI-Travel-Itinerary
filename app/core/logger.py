"""Logging configuration for Travel Planner application."""

import logging
import sys
from datetime import datetime
from pathlib import Path

# Constants
LOGS_DIR = Path("logs")
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# Ensure logs directory exists
LOGS_DIR.mkdir(exist_ok=True)

LOG_FILE = LOGS_DIR / f"log_{datetime.now().strftime('%Y-%m-%d')}.log"

# Track if root logger is configured
_logger_configured = False


def _configure_root_logger() -> None:
    """Configure root logger with file and console handlers."""
    global _logger_configured
    if _logger_configured:
        return

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # File handler
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(LOG_FORMAT, DATE_FORMAT))

    # Console handler (for development)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter(LOG_FORMAT, DATE_FORMAT))

    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)

    _logger_configured = True


def get_logger(name: str) -> logging.Logger:
    """Get a configured logger instance.

    Args:
        name: Name of the logger (typically __name__ or class name).

    Returns:
        Configured logger instance.
    """
    _configure_root_logger()
    return logging.getLogger(name)
