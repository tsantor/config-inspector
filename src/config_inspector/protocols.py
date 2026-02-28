"""Protocol definitions for dependency injection."""

from abc import ABC
from abc import abstractmethod
from datetime import datetime


class SizeFormatter(ABC):
    """Protocol for formatting byte sizes to human-readable strings."""

    @abstractmethod
    def format(self, size_bytes: int) -> str: ...


class DateTimeFormatter(ABC):
    """Protocol for formatting datetime objects to strings."""

    @abstractmethod
    def format(self, dt: datetime) -> str: ...
