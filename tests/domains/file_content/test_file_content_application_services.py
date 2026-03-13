from config_inspector.file_content import FileContentService
from config_inspector.file_content import FileMetadataService


class DummySizeFormatter:
    def format(self, size):
        return f"{size} bytes"


class DummyDateTimeFormatter:
    def format(self, dt):
        return dt.strftime("%Y-%m-%d %H:%M:%S")


def test_file_metadata_service(tmp_path):
    file = tmp_path / "test.py"
    file.write_text("print('hello')")

    service = FileMetadataService(
        size_formatter=DummySizeFormatter(), datetime_formatter=DummyDateTimeFormatter()
    )

    meta = service.get_metadata(file, label="mylabel")
    assert meta.label == "mylabel"
    assert meta.filepath == file
    assert meta.name == "test.py"
    assert meta.ext == ".py"
    assert meta.size.endswith("bytes")
    assert meta.lang == "python"
    assert isinstance(meta.modified, str)


def test_file_content_service_payload(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("hello world")

    meta_service = FileMetadataService(
        size_formatter=DummySizeFormatter(), datetime_formatter=DummyDateTimeFormatter()
    )
    content_service = FileContentService(meta_service, max_size_bytes=100)

    payload = content_service.get_payload(file, key="myfile", label="lbl")
    assert "myfile" in payload
    assert payload["myfile"]["label"] == "lbl"
    assert payload["myfile"]["name"] == "test.txt"
    assert payload["myfile"]["ext"] == ".txt"
    assert payload["myfile"]["size"].endswith("bytes")
    assert payload["myfile"]["lang"] == "text"
    assert isinstance(payload["myfile"]["modified"], str)
    assert payload["myfile"]["content"] == "hello world"
