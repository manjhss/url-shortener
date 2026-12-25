from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config import check_db_connection, logger
from src.features import health_router, urls_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await check_db_connection()
    logger.info("Application started")

    yield

    # Shutdown
    logger.info("Application stopped")


app = FastAPI(
    title="url-shortener",
    description="a URL shortening service",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(urls_router)
