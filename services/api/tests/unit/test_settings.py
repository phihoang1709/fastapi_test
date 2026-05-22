"""Unit tests for app settings."""

import importlib
import sys

import pytest
from pydantic import ValidationError


@pytest.mark.parametrize("key", ["APP_NAME", "ENV", "DATABASE_URL"])
def test_settings_requires_critical_env(monkeypatch: pytest.MonkeyPatch, key: str) -> None:
    monkeypatch.setenv("APP_NAME", "Test App")
    monkeypatch.setenv("ENV", "test")
    monkeypatch.setenv("DATABASE_URL", "postgresql+asyncpg://u:p@localhost:5432/test")
    monkeypatch.delenv(key, raising=False)

    if "app.core.config" in sys.modules:
        del sys.modules["app.core.config"]

    with pytest.raises(ValidationError):
        config = importlib.import_module("app.core.config")
        config.Settings(_env_file=None)
