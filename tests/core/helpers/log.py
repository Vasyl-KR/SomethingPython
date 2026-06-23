import sys
from datetime import datetime
from pathlib import Path

from loguru import logger

_logs_dir = Path(__file__).parent.parent.parent.parent / "logs"
_logs_dir.mkdir(exist_ok=True)
_log_file = _logs_dir / f"test-run-{datetime.now():%Y%m%d}.log"

logger.remove()
logger.add(sys.stdout, format="[{time:HH:mm:ss} {level}] {message}", level="DEBUG")
logger.add(
    _log_file,
    format="{time:YYYY-MM-DD HH:mm:ss} [{level}] {message}",
    level="DEBUG",
    rotation="1 day",
)


class Log:
    @staticmethod
    def info(message: str) -> None:
        logger.info(message)

    @staticmethod
    def debug(message: str) -> None:
        logger.debug(message)

    @staticmethod
    def warning(message: str) -> None:
        logger.warning(message)

    @staticmethod
    def error(message: str, exc: Exception = None) -> None:
        if exc:
            logger.opt(exception=exc).error(message)
        else:
            logger.error(message)
