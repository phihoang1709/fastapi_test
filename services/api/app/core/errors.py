"""Consistent error responses."""

from typing import Any

from common import ErrorResponse
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


class ApiError(Exception):
    def __init__(self, code: str, message: str, details: dict[str, str] | None = None) -> None:
        self.code = code
        self.message = message
        self.details = details or {}
        super().__init__(message)


def _as_payload(code: str, message: str, details: dict[str, str] | None = None) -> dict[str, Any]:
    return ErrorResponse(code=code, message=message, details=details).model_dump(exclude_none=True)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApiError)
    async def handle_api_exception(_: Request, exc: ApiError) -> JSONResponse:
        return JSONResponse(
            status_code=400,
            content=_as_payload(exc.code, exc.message, exc.details),
        )

    @app.exception_handler(HTTPException)
    async def handle_http_exception(_: Request, exc: HTTPException) -> JSONResponse:
        payload = _as_payload(
            code="http_error",
            message=str(exc.detail),
            details={"status_code": str(exc.status_code)},
        )
        return JSONResponse(status_code=exc.status_code, content=payload)

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(_: Request, exc: RequestValidationError) -> JSONResponse:
        details = {"errors": str(exc.errors())}
        payload = _as_payload(
            code="validation_error",
            message="Request validation failed",
            details=details,
        )
        return JSONResponse(status_code=422, content=payload)
