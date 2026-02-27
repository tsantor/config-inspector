from config_inspector.manager import ConfigManager
from config_inspector.updaters import IniConfigUpdater
from config_inspector.updaters import JsonConfigUpdater
from config_inspector.updaters import PlainTextUpdater
from config_inspector.updaters import TomlConfigUpdater
from config_inspector.updaters import updater_factory


def test_manager_extension_policy_characterization():
    manager = ConfigManager()

    assert isinstance(manager.updaters[".ini"], IniConfigUpdater)
    assert isinstance(manager.updaters[".cfg"], IniConfigUpdater)
    assert isinstance(manager.updaters[".json"], JsonConfigUpdater)
    # Current behavior keeps TOML as plain text to preserve comments.
    assert isinstance(manager.updaters[".toml"], PlainTextUpdater)


def test_factory_extension_policy_characterization():
    assert isinstance(updater_factory(".ini"), IniConfigUpdater)
    assert isinstance(updater_factory(".toml"), TomlConfigUpdater)
    assert isinstance(updater_factory(".json"), JsonConfigUpdater)
    assert isinstance(updater_factory(".txt"), PlainTextUpdater)
    assert isinstance(updater_factory(".cfg"), PlainTextUpdater)
    assert isinstance(updater_factory(".unknown"), PlainTextUpdater)
