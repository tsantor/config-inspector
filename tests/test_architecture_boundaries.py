import ast
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parents[1] / "src" / "config_inspector"


def _module_file(name: str) -> Path:
    return SRC_ROOT / f"{name}.py"


def _internal_import_modules(filepath: Path) -> set[str]:
    """Collect top-level internal module imports from a Python file."""
    tree = ast.parse(filepath.read_text(encoding="utf-8"))
    imports: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith("config_inspector."):
                    imports.add(alias.name.split(".", maxsplit=2)[1])
        elif isinstance(node, ast.ImportFrom):
            if node.module is None:
                continue
            if node.module.startswith("config_inspector."):
                imports.add(node.module.split(".", maxsplit=2)[1])
    return imports


def test_domain_module_has_no_internal_dependencies():
    assert _internal_import_modules(_module_file("domain")) == set()


def test_models_module_has_no_internal_dependencies():
    assert _internal_import_modules(_module_file("models")) == set()


def test_protocols_module_has_no_internal_dependencies():
    assert _internal_import_modules(_module_file("protocols")) == set()


def test_domain_does_not_import_service_or_operations_layers():
    imports = _internal_import_modules(_module_file("domain"))
    assert "services" not in imports
    assert "operations" not in imports


def test_operations_does_not_depend_on_domain_module():
    imports = _internal_import_modules(_module_file("operations"))
    assert "domain" not in imports
