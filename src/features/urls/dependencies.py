from fastapi import Depends
from psycopg import AsyncConnection

from src.config import get_connection

from .repository import URLRepository
from .service import URLService


def get_url_service(
    conn: AsyncConnection = Depends(get_connection),
) -> URLService:
    repository = URLRepository(conn)
    return URLService(repository)
