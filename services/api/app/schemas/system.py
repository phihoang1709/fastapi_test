"""Pydantic schemas for system endpoints."""

from pydantic import BaseModel


class PingResponse(BaseModel):
    message: str
