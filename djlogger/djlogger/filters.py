import logging


class DebugInfoFilter(logging.Filter):
    def filter(self, record):
        return record.levelno < logging.WARNING


class WarningFilter(logging.Filter):
    def filter(self, record):
        return logging.WARNING <= record.levelno < logging.ERROR