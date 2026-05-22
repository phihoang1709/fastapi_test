"""System endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.schemas.system import PingResponse
from app.security.dependencies import CurrentActor, get_current_actor
from app.services.system_service import SystemService, get_system_service

router = APIRouter()


@router.get("/ping", response_model=PingResponse)
async def ping(
    _: Annotated[CurrentActor, Depends(get_current_actor)],
    service: Annotated[SystemService, Depends(get_system_service)],
) -> PingResponse:
    return await service.ping()
