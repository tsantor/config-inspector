from pathlib import Path

from config_inspector.registry.application.service import RegistryService

EXPECTED_FILE_COUNT = 2


class DummyMeta:
    def __init__(self, path, label):
        self.path = str(path)
        self.label = label


class DummyMetadataService:
    def get_metadata(self, filepath, label=None):
        return DummyMeta(filepath, label)


def test_register_and_get_all_metadata(tmp_path):
    service = DummyMetadataService()
    registry = RegistryService(service)

    file1 = tmp_path / "file1.txt"
    file1.write_text("abc")
    file2 = tmp_path / "file2.txt"
    file2.write_text("def")

    registry.register(file1, label="A")
    registry.register(file2)

    metas = registry.get_all_metadata()
    assert len(metas) == EXPECTED_FILE_COUNT
    assert metas[0].path == str(file1)
    assert metas[0].label == "A"
    assert metas[1].path == str(file2)
    assert metas[1].label is None


def test_list_files(tmp_path):
    service = DummyMetadataService()
    registry = RegistryService(service)

    file1 = tmp_path / "file1.txt"
    file1.write_text("abc")
    file2 = tmp_path / "file2.txt"
    file2.write_text("def")

    registry.register(file1, label="A")
    registry.register(file2)

    files = registry.list_files()
    assert len(files) == EXPECTED_FILE_COUNT
    assert files[0] == (Path(file1), "A")
    assert files[1] == (Path(file2), None)
