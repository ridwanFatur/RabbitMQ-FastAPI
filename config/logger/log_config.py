
from typing import ClassVar
from pydantic import BaseModel


class LogConfig:
    """Logging configuration to be set for the server"""

    LOGGER_NAME = "example-service"
    LOG_FORMAT = "%(levelprefix)s | %(asctime)s | %(message)s"
    LOG_LEVEL = "DEBUG"

    @classmethod
    def get_config(cls):
        return {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "default": {
                    "()": "uvicorn.logging.DefaultFormatter",
                    "fmt": cls.LOG_FORMAT,
                    "datefmt": "%Y-%m-%d %H:%M:%S",
                },
            },
            "handlers": {
                "default": {
                    "formatter": "default",
                    "class": "logging.StreamHandler",
                    "stream": "ext://sys.stderr",
                },
            },
            "loggers": {
                cls.LOGGER_NAME: {
                    "handlers": ["default"],
                    "level": cls.LOG_LEVEL,
                },
            },
        }

