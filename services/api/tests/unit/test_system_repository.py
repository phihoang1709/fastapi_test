"""Unit tests for repository layer."""

from unittest.mock import AsyncMock

import pytest
from app.repositories.system_repository import SystemRepository


@pytest.mark.asyncio
async def test_ping_db_executes_query() -> None:
    session = AsyncMock()
    repository = SystemRepository(session=session)

    assert await repository.ping_db() is True
    session.execute.assert_awaited_once()
