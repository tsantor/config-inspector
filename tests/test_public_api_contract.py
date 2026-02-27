import inspect
from pathlib import Path

import config_inspector
from config_inspector import __all__
from config_inspector.manager import ConfigManager
from config_inspector.services import FileContentService
from config_inspector.updaters import updater_factory

EXPECTED_PUBLIC_EXPORTS = [
    "ArchiveExtractor",
    "ConfigManager",
    "FileContentService",
    "FileDownloader",
    "FileMeta",
    "FileMetadataService",
    "FilePayload",
    "FileRegistry",
    "IniConfigUpdater",
    "JsonConfigUpdater",
    "PlainTextUpdater",
    "TomlConfigUpdater",
    "updater_factory",
]


def test_public_exports_are_stable():
    assert __all__ == EXPECTED_PUBLIC_EXPORTS


def test_public_exports_resolve_to_symbols():
    for symbol_name in __all__:
        assert hasattr(config_inspector, symbol_name)


def test_config_manager_update_signature_contract():
    signature = inspect.signature(ConfigManager.update)
    assert list(signature.parameters) == ["self", "filepath", "content"]
    assert signature.return_annotation is None


def test_updater_factory_signature_contract():
    signature = inspect.signature(updater_factory)
    assert list(signature.parameters) == ["file_extension"]


def test_file_content_service_get_payload_signature_contract():
    signature = inspect.signature(FileContentService.get_payload)
    assert list(signature.parameters) == ["self", "filepath", "key", "label"]
    assert signature.parameters["filepath"].annotation is Path
