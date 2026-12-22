import uvicorn

from src.config.logger import logger
from src.config.settings import settings


def server():
    logger.info(f"starting server on {settings.host}:{settings.port}")
    uvicorn.run(
        "src.app:app",
        host=settings.host,
        port=settings.port,
    )


if __name__ == "__main__":
    server()
