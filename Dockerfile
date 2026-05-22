# syntax=docker/dockerfile:1.7
FROM python:3.12-slim AS builder

ENV UV_LINK_MODE=copy
COPY --from=ghcr.io/astral-sh/uv:0.5.25 /uv /uvx /bin/
WORKDIR /workspace

COPY pyproject.toml uv.lock ./
COPY libs/common/pyproject.toml libs/common/pyproject.toml
COPY services/api/pyproject.toml services/api/pyproject.toml
RUN uv sync --frozen --project services/api --no-dev

COPY libs/common libs/common
COPY services/api services/api
RUN uv sync --frozen --project services/api --no-dev

FROM python:3.12-slim AS runtime
RUN useradd -m appuser
WORKDIR /app

COPY --from=builder /workspace /app
USER appuser

EXPOSE 8000
CMD ["/app/services/api/.venv/bin/uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]