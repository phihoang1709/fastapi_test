"""Migration tests with SQLite to validate upgrade/downgrade flow."""

from pathlib import Path

from alembic import command
from alembic.config import Config


def test_migration_upgrade_and_downgrade(tmp_path: Path) -> None:
    db_path = tmp_path / "migrations.db"
    cfg = Config("services/api/alembic.ini")
    cfg.set_main_option("script_location", "services/api/alembic")
    cfg.set_main_option("sqlalchemy.url", f"sqlite+aiosqlite:///{db_path.as_posix()}")

    command.upgrade(cfg, "head")
    command.downgrade(cfg, "base")
