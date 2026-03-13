"""Application ports for updater behaviors."""

from abc import ABC
from abc import abstractmethod
from pathlib import Path


class ConfigUpdater(ABC):
    """Application port: update a config-like file with new content."""

    @abstractmethod
    def update(self, filepath: Path, content) -> None:
        """Update the configuration file with new content."""
