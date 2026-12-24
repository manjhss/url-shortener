from fastapi import APIRouter, status
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class URLResponse(BaseModel):
    status: str


@router.get("/health", status_code=status.HTTP_200_OK, response_model=URLResponse)
def health_check():
    return URLResponse(status="OK")
