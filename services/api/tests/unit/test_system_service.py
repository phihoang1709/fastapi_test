"""Unit tests for service layer."""

import pytest
from app.services.system_service import SystemService


@pytest.mark.asyncio
async def test_ping_returns_pong() -> None:
    service = SystemService()
    result = await service.ping()
    assert result.message == "pong"
