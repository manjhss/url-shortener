from fastapi import APIRouter, Depends, HTTPException, status

from src.features.urls.dependencies import get_url_service
from src.features.urls.schema import URLCreate, URLResponse
from src.features.urls.service import URLService

router = APIRouter(tags=["urls"])


@router.post(
    "/urls",
    status_code=status.HTTP_201_CREATED,
    response_model=URLResponse,
)
async def create_short_url(
    payload: URLCreate,
    service: URLService = Depends(get_url_service),
):
    url = await service.create_short_url(str(payload.long_url))
    return URLResponse(data=url)


@router.get(
    "/urls/{short_code}",
    status_code=status.HTTP_200_OK,
    response_model=URLResponse,
)
async def get_short_url(
    short_code: str,
    service: URLService = Depends(get_url_service),
):
    url = await service.get_by_short_code(short_code)

    if url is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="URL not found",
        )

    return URLResponse(data=url)
