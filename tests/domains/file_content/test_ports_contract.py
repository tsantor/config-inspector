from config_inspector.file_content.application.ports import DateTimeFormatter
from config_inspector.file_content.application.ports import SizeFormatter


def test_ports_are_declared_as_expected():
    assert SizeFormatter.__name__ == "SizeFormatter"
    assert DateTimeFormatter.__name__ == "DateTimeFormatter"
