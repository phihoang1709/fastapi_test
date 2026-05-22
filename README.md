# FastAPI Monorepo Baseline

## Stack
- FastAPI + Uvicorn
- SQLAlchemy 2 async + asyncpg
- Alembic migrations
- uv workspace + Taskfile
- Docker Compose (API + Postgres)

## Quick Start
1. `task bootstrap`
2. `task docker-up`
3. `task db-up`
4. `task dev`

## Endpoints
- `GET /healthz`
- `GET /readyz`
- `GET /api/v1/system/ping`