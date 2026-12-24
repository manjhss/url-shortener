import secrets
import string

from src.features.urls.repository import URLRepository
from src.features.urls.schema import URLData


class URLService:
    def __init__(self, repository: URLRepository) -> None:
        self.repository = repository

    @staticmethod
    def _generate_short_code(length: int = 6) -> str:
        characters = string.ascii_letters + string.digits
        return "".join(secrets.choice(characters) for _ in range(length))

    async def create_short_url(self, long_url: str) -> URLData:
        short_code = self._generate_short_code()

        return await self.repository.create(
            long_url=long_url,
            short_code=short_code,
        )

    async def get_by_short_code(self, short_code: str) -> URLData | None:
        return await self.repository.get_by_short_code(short_code)
