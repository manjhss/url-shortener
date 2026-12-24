from collections.abc import AsyncGenerator

import psycopg

from .logger import logger
from .settings import settings


async def get_connection() -> AsyncGenerator[psycopg.AsyncConnection, None]:
    """Get a PostgreSQL connection."""
    conn = await psycopg.AsyncConnection.connect(
        settings.database_url.get_secret_value()
    )

    try:
        yield conn
        await conn.commit()
    except Exception:
        await conn.rollback()
        raise
    finally:
        await conn.close()


async def check_db_connection() -> None:
    """Check database connectivity on application startup."""
    async with await psycopg.AsyncConnection.connect(
        settings.database_url.get_secret_value()
    ) as conn:
        await conn.execute("SELECT 1")
        logger.info("Database Connection OK")
