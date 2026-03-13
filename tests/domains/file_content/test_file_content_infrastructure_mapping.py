from pathlib import Path

from config_inspector.file_content.domain.entities import FileMeta
from config_inspector.file_content.infrastructure.mappers import PayloadAssembler
from config_inspector.file_content.infrastructure.repository import FileReader


def test_file_reader_decode_replacement(tmp_path):
    file = tmp_path / "binary.bin"
    file.write_bytes(b"a\xffb")

    assert FileReader().read(file) == "a\ufffdb"


def test_payload_assembler_returns_file_payload():
    assembler = PayloadAssembler()
    dummy_path = Path("dummy.txt")

    payload = assembler.assemble(
        FileMeta(
            label="l",
            filepath=dummy_path,
            name="dummy.txt",
            ext=".txt",
            size="1 bytes",
            lang="text",
            modified="2024-01-01 00:00:00",
        ),
        "content",
    )
    assert payload.meta.name == "dummy.txt"
    assert payload.content == "content"
