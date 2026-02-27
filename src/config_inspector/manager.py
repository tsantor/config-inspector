import logging
from pathlib import Path

from config_inspector.domain import MANAGER_UPDATER_POLICY
from config_inspector.domain import UpdaterKind
from config_inspector.domain import resolve_updater_kind
from config_inspector.updaters import ConfigUpdater
from config_inspector.updaters import IniConfigUpdater
from config_inspector.updaters import JsonConfigUpdater
from config_inspector.updaters import PlainTextUpdater

# from config_inspector.updaters import TomlConfigUpdater

logger = logging.getLogger(__name__)


class ConfigManager:
    """Facade for managing configuration files."""

    def __init__(self):
        self.updaters = self._build_default_updaters()

    def _build_default_updaters(self) -> dict[str, ConfigUpdater]:
        by_kind: dict[UpdaterKind, ConfigUpdater] = {
            UpdaterKind.INI: IniConfigUpdater(),
            UpdaterKind.JSON: JsonConfigUpdater(),
            UpdaterKind.PLAIN_TEXT: PlainTextUpdater(),
        }
        return {
            extension: by_kind[kind]
            for extension, kind in MANAGER_UPDATER_POLICY.items()
        }

    def update(self, filepath: Path, content: str | dict) -> None:
        """Update config file using appropriate updater."""
        ext = filepath.suffix
        updater = self.updaters.get(ext.lower())
        if updater is None:
            # Resolve via policy to keep a single source of domain rules.
            # This raises ValueError for unknown extensions.
            resolve_updater_kind(ext, MANAGER_UPDATER_POLICY)
            msg = f"No updater found for file type: {ext.lower()}"
            logging.error(msg)
            raise ValueError(msg)

        updater.update(filepath, content)

    def register_updater(self, extension: str, updater: ConfigUpdater) -> None:
        """Register custom updater for file extension."""
        self.updaters[extension] = updater
