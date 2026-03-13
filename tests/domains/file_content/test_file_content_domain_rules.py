import re

import pytest

from config_inspector.file_content.domain.exceptions import FileTooLargeError
from config_inspector.file_content.domain.rules import FileSizePolicy


def test_file_size_policy_is_valid(tmp_path):
    file = tmp_path / "small.txt"
    file.write_text("abc")

    policy = FileSizePolicy(max_size_bytes=10)
    assert policy.is_valid(file)


def test_file_size_policy_raises_when_too_large(tmp_path):
    file = tmp_path / "big.txt"
    file.write_text("x" * 10)
    policy = FileSizePolicy(max_size_bytes=5)
    escaped_path = re.escape(str(file))

    with pytest.raises(
        FileTooLargeError,
        match=rf"^File {escaped_path} is too large \(10 bytes, max 5 bytes\)$",
    ):
        policy.ensure_within_limit(file)
