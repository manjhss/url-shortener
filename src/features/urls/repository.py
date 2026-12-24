from psycopg import AsyncConnection

from src.features.urls.schema import URLData


class URLRepository:
    def __init__(self, conn: AsyncConnection):
        self.conn = conn

    async def create(self, long_url: str, short_code: str) -> URLData:
        query = """
            INSERT INTO urls (long_url, short_code)
            VALUES (%s, %s)
            RETURNING id, long_url, short_code, created_at;
        """

        async with self.conn.cursor() as cur:
            await cur.execute(query, (long_url, short_code))
            row = await cur.fetchone()

        return URLData(
            id=row[0],
            long_url=row[1],
            short_code=row[2],
            created_at=row[3],
        )

    async def get_by_short_code(self, short_code: str) -> URLData | None:
        query = """
            SELECT * FROM urls
            WHERE short_code = %s;
        """

        async with self.conn.cursor() as cur:
            await cur.execute(query, (short_code,))
            row = await cur.fetchone()

        if row is None:
            return None

        return URLData(
            id=row[0],
            long_url=row[1],
            short_code=row[2],
            created_at=row[3],
        )
