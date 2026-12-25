import asyncio
import sys

import uvicorn

from src.config import get_settings, logger


def loop_factory() -> asyncio.AbstractEventLoop:
    if sys.platform == "win32":
        return asyncio.SelectorEventLoop()
    return asyncio.new_event_loop()


def server() -> None:
    settings = get_settings()

    logger.info(f"Starting server on {settings.host}:{settings.port}")

    try:
        uvicorn.run(
            "src.app:app",
            host=settings.host,
            port=settings.port,
            loop="src.server:loop_factory",
        )
    finally:
        logger.info(f"Server stopped on {settings.host}:{settings.port}")


if __name__ == "__main__":
    server()
