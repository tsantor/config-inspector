from config_inspector.updaters.infrastructure.factory import updater_factory
from config_inspector.updaters.infrastructure.repository import IniConfigUpdater
from config_inspector.updaters.infrastructure.repository import JsonConfigUpdater
from config_inspector.updaters.infrastructure.repository import PlainTextUpdater
from config_inspector.updaters.infrastructure.repository import TomlConfigUpdater


def test_factory_extension_policy_characterization():
    assert isinstance(updater_factory(".ini"), IniConfigUpdater)
    assert isinstance(updater_factory(".toml"), TomlConfigUpdater)
    assert isinstance(updater_factory(".json"), JsonConfigUpdater)
    assert isinstance(updater_factory(".txt"), PlainTextUpdater)
    assert isinstance(updater_factory(".cfg"), PlainTextUpdater)
    assert isinstance(updater_factory(".unknown"), PlainTextUpdater)
