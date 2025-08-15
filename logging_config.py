import json
import logging
import os
from datetime import datetime, timezone
from typing import Any, Dict


_ROOT_CONFIGURED = False


class JsonFormatter(logging.Formatter):
    """Format logs as structured JSON with consistent fields."""

    def format(self, record: logging.LogRecord) -> str:  # noqa: D401
        base: Dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Capture any custom attributes provided via `extra={...}`
        standard = set(vars(logging.makeLogRecord({})).keys()) | set(
            ["asctime", "message"]
        )
        extras = {
            key: value
            for key, value in record.__dict__.items()
            if key not in standard and not key.startswith("_")
        }
        if extras:
            base["extra"] = extras

        return json.dumps(base, ensure_ascii=False)


def _configure_root_logger() -> None:
    global _ROOT_CONFIGURED
    if _ROOT_CONFIGURED:
        return

    log_level = os.getenv("LOG_LEVEL", "INFO").upper()
    log_format = os.getenv("LOG_FORMAT", "text").lower()

    handler = logging.StreamHandler()
    if log_format == "json":
        handler.setFormatter(JsonFormatter())
    else:
        # Human-readable format
        handler.setFormatter(
            logging.Formatter(
                fmt="%(asctime)s %(levelname)s %(name)s - %(message)s",
                datefmt="%Y-%m-%dT%H:%M:%S%z",
            )
        )

    root = logging.getLogger()
    root.setLevel(getattr(logging, log_level, logging.INFO))

    # Avoid duplicate handlers when re-imported
    if not root.handlers:
        root.addHandler(handler)

    _ROOT_CONFIGURED = True


def init_logging(logger_name: str) -> logging.Logger:
    """Initialize and return a module-level logger.

    Honors env vars:
    - LOG_LEVEL: DEBUG, INFO, WARNING, ERROR (default: INFO)
    - LOG_FORMAT: text | json (default: text)
    """

    _configure_root_logger()
    logger = logging.getLogger(logger_name)

    # Allow raising level per-module via LOG_LEVEL
    env_log_level = os.getenv("LOG_LEVEL")
    if env_log_level:
        try:
            logger.setLevel(getattr(logging, env_log_level.upper()))
        except AttributeError:
            # Ignore invalid level and keep inherited level
            pass

    return logger


