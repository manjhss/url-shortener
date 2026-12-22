import uvicorn

from src.config import logger, settings


def server():
    logger.info(f"starting server on {settings.host}:{settings.port}")
    uvicorn.run(
        "src.app:app",
        host=settings.host,
        port=settings.port,
    )
    logger.info(f"stopping server on {settings.host}:{settings.port}")


if __name__ == "__main__":
    server()
