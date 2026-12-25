from collections.abc import AsyncGenerator

import psycopg
from fastapi import Depends

from .logger import logger
from .settings import Settings, get_settings


async def get_connection(
    settings: Settings = Depends(get_settings),
) -> AsyncGenerator[psycopg.AsyncConnection, None]:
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
    settings = get_settings()

    try:
        async with await psycopg.AsyncConnection.connect(
            settings.database_url.get_secret_value()
        ) as conn:
            await conn.execute("SELECT 1")
            logger.info("Database Connection OK")
    except psycopg.Error as e:
        logger.exception("Database connection failed")
        raise RuntimeError("Database connection failed") from e
