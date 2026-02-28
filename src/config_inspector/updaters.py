"""Configuration file updaters using the Strategy pattern."""

import configparser
import json
import logging
from abc import ABC
from abc import abstractmethod
from pathlib import Path

import toml

from config_inspector.domain import FACTORY_UPDATER_POLICY
from config_inspector.domain import UpdaterKind
from config_inspector.domain import resolve_updater_kind

logger = logging.getLogger(__name__)


class ConfigUpdater(ABC):
    """Abstract base class for configuration file updaters."""

    @abstractmethod
    def update(self, filepath: Path, content) -> None:
        """Update the configuration file with new content."""


class IniConfigUpdater(ConfigUpdater):
    """Updates INI configuration files with validation."""

    def update(self, filepath: Path, content: str) -> None:
        # Validate by parsing
        config = configparser.ConfigParser()
        try:
            config.read_string(content)
        except configparser.MissingSectionHeaderError as err:
            logger.warning("INI decode error: %s", err)
            raise

        filepath.write_text(content, encoding="utf8", errors="replace")


class TomlConfigUpdater(ConfigUpdater):
    """Updates TOML configuration files with merging."""

    def update(self, filepath: Path, content: dict) -> None:
        """Update TOML config file, merging with existing content."""
        # Load existing config
        try:
            existing = toml.loads(filepath.read_text(encoding="utf8"))
        except toml.TomlDecodeError as err:
            logger.warning("TOML decode error: %s", err)
            raise

        # Merge and save
        existing.update(content)
        filepath.write_text(toml.dumps(existing), encoding="utf8", errors="replace")


class JsonConfigUpdater(ConfigUpdater):
    """Updates JSON configuration files with merging."""

    def update(self, filepath: Path, content: dict) -> None:
        """Update JSON config file, merging with existing content."""
        # Load existing config
        try:
            existing = json.loads(filepath.read_text(encoding="utf8"))
        except json.JSONDecodeError as err:
            logger.warning("JSON decode error: %s", err)
            raise

        # Merge and save
        existing.update(content)
        filepath.write_text(
            json.dumps(existing, indent=4), encoding="utf8", errors="replace"
        )


class PlainTextUpdater(ConfigUpdater):
    """Updates plain text files without validation."""

    def update(self, filepath: Path, content: str) -> None:
        """Update plain text file (e.g., .bat, .sh, .txt)."""
        filepath.write_text(content, encoding="utf8", errors="replace")


def updater_factory(file_extension: str) -> ConfigUpdater:
    """Factory function to get appropriate ConfigUpdater based on file extension."""
    kind = resolve_updater_kind(
        file_extension,
        FACTORY_UPDATER_POLICY,
        default=UpdaterKind.PLAIN_TEXT,
    )
    if kind is UpdaterKind.INI:
        return IniConfigUpdater()
    if kind is UpdaterKind.TOML:
        return TomlConfigUpdater()
    if kind is UpdaterKind.JSON:
        return JsonConfigUpdater()
    return PlainTextUpdater()
