"""Application ports for file content services."""

from abc import ABC
from abc import abstractmethod
from datetime import datetime
from pathlib import Path

from config_inspector.file_content.domain.entities import FileMeta
from config_inspector.file_content.domain.entities import FilePayload


class SizeFormatter(ABC):
    """Port for formatting byte sizes to human-readable strings."""

    @abstractmethod
    def format(self, size_bytes: int) -> str: ...


class DateTimeFormatter(ABC):
    """Port for formatting datetime objects to strings."""

    @abstractmethod
    def format(self, dt: datetime) -> str: ...


class FileReaderPort(ABC):
    """Port for reading file text."""

    @abstractmethod
    def read(self, filepath: Path) -> str: ...


class PayloadMapperPort(ABC):
    """Port for combining metadata and content into a payload object."""

    @abstractmethod
    def assemble(self, meta: FileMeta, content: str) -> FilePayload: ...
