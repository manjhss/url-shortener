import psycopg

from src.config.logger import logger
from src.config.settings import settings


async def get_connection():
    """Get a PostgreSQL connection."""
    return await psycopg.AsyncConnection.connect(
        settings.database_url.get_secret_value()
    )


async def check_db_connection() -> None:
    """Check database connectivity on application startup."""
    async with await get_connection() as conn:
        await conn.execute("SELECT 1")
        logger.info("Database Connection OK")
