from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, HttpUrl


class URLCreate(BaseModel):
    long_url: HttpUrl


class URLData(BaseModel):
    id: UUID
    long_url: HttpUrl
    short_code: str
    created_at: datetime


class URLResponse(BaseModel):
    data: URLData
