from contextlib import asynccontextmanager

import psycopg
from fastapi import FastAPI

from src.config import check_db_connection, logger
from src.features import health_router, urls_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    try:
        await check_db_connection()
        logger.info("Application started")
    except psycopg.Error as e:
        logger.exception("Database connection failed")
        raise RuntimeError("Database connection failed") from e

    yield

    # Shutdown
    logger.info("Application stopped")


app = FastAPI(
    title="url-shortener",
    description="a URL shortening service",
    lifespan=lifespan,
)

app.include_router(health_router)
app.include_router(urls_router)
