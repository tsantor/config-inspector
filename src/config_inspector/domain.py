"""Domain rules for selecting config updater strategies by extension."""

from enum import Enum


class UpdaterKind(str, Enum):
    INI = "ini"
    JSON = "json"
    TOML = "toml"
    PLAIN_TEXT = "plain_text"


MANAGER_UPDATER_POLICY: dict[str, UpdaterKind] = {
    ".ini": UpdaterKind.INI,
    ".cfg": UpdaterKind.INI,
    # Keep TOML as plain text in manager to preserve comments.
    ".toml": UpdaterKind.PLAIN_TEXT,
    ".json": UpdaterKind.JSON,
    ".bat": UpdaterKind.PLAIN_TEXT,
    ".ps1": UpdaterKind.PLAIN_TEXT,
    ".cmd": UpdaterKind.PLAIN_TEXT,
    ".sh": UpdaterKind.PLAIN_TEXT,
    ".js": UpdaterKind.PLAIN_TEXT,
}

FACTORY_UPDATER_POLICY: dict[str, UpdaterKind] = {
    ".ini": UpdaterKind.INI,
    ".toml": UpdaterKind.TOML,
    ".json": UpdaterKind.JSON,
    ".txt": UpdaterKind.PLAIN_TEXT,
    ".sh": UpdaterKind.PLAIN_TEXT,
    ".bat": UpdaterKind.PLAIN_TEXT,
}


def normalize_extension(file_extension: str) -> str:
    """Normalize and lower-case extensions for lookup."""
    return file_extension.strip().lower()


def resolve_updater_kind(
    file_extension: str,
    policy: dict[str, UpdaterKind],
    default: UpdaterKind | None = None,
) -> UpdaterKind:
    """
    Resolve updater kind from policy.

    Raises:
        ValueError: When extension is missing and no default is provided.
    """
    ext = normalize_extension(file_extension)
    kind = policy.get(ext)
    if kind is not None:
        return kind
    if default is not None:
        return default
    msg = f"No updater found for file type: {ext}"
    raise ValueError(msg)
