"""Database interaction for system concerns."""

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


class SystemRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def ping_db(self) -> bool:
        await self.session.execute(text("SELECT 1"))
        return True
