"""Service layer for system endpoints."""

from app.schemas.system import PingResponse


class SystemService:
    def __init__(self) -> None:
        pass

    async def ping(self) -> PingResponse:
        return PingResponse(message="pong")


def get_system_service() -> SystemService:
    return SystemService()
