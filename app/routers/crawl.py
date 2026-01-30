from fastapi import APIRouter, HTTPException
from app.models import CrawlRequest, CrawlResponse
from app.services import ScraperService

router = APIRouter(prefix="/crawl", tags=["crawl"])


scraper_service = ScraperService()


@router.post("", response_model=CrawlResponse)
async def crawl_url(request: CrawlRequest) -> CrawlResponse:

    try:
        result = scraper_service.crawl_url(str(request.url))
        return result
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to crawl URL: {str(e)}"
        )
