# Run smoke tests to verify that the package can be built and installed correctly.
uv run ruff check src tests scripts && \
  uv run pytest -q --cov=config_inspector --cov-report=term --cov-fail-under=100 && \
  uv run python -m build --sdist --wheel && \
  uv run python scripts/verify_dist_artifacts.py && \
  python -m venv .pkg-smoke && \
  .pkg-smoke/bin/pip install --upgrade pip && \
  .pkg-smoke/bin/pip install dist/*.whl && \
  .pkg-smoke/bin/python -c "import config_inspector; assert config_inspector.__version__"

# Clean up
rm -rf .pkg-smoke
