import requests
from bs4 import BeautifulSoup
from typing import List, Optional, Dict
from app.models.schemas import ContentItem, CrawlResponse


class ScraperService:
    
    def __init__(self, timeout: int = 10):

        self.timeout = timeout
    
    def crawl_url(self, url: str) -> CrawlResponse:

        # Fetch the page
        headers = self._get_headers()
        response = requests.get(url, timeout=self.timeout, headers=headers)
        soup = BeautifulSoup(response.text, "lxml")
        
        # Clean unwanted elements
        self._remove_unwanted_elements(soup)
        
        # Extract title
        title = self._extract_title(soup)
        
        # Extract meta description
        meta_description = self._extract_meta_description(soup)
        
        # Extract content
        content = self._extract_content(soup)
        
        return CrawlResponse(
            url=url,
            title=title,
            meta_description=meta_description,
            content=content
        )
    
    def _remove_unwanted_elements(self, soup: BeautifulSoup) -> None:

        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()
    
    def _extract_title(self, soup: BeautifulSoup) -> Optional[str]:

        # Try product title first (Amazon-specific)
        title_tag = soup.select_one("#productTitle")
        if title_tag:
            return title_tag.text.strip()
        
        # Fallback to regular title tag
        title_tag = soup.find("title")
        if title_tag:
            return title_tag.text.strip()
        
        return None
    
    def _extract_meta_description(self, soup: BeautifulSoup) -> Optional[str]:

        meta_desc_tag = soup.find("meta", attrs={"name": "description"})
        if meta_desc_tag and meta_desc_tag.get("content"):
            return meta_desc_tag["content"]
        return None
    
    def _extract_content(self, soup: BeautifulSoup) -> List[ContentItem]:

        results = []
        for tag in soup.select("p, h1, h2"):
            text = tag.get_text(strip=True)
            if text:
                results.append(ContentItem(
                    tag=tag.name,
                    text=text
                ))
        return results
    
    def _get_headers(self):
        
        HEADERS = {
            "User-Agent": (
                "BrightEdge-Crawler/1.0 (+https://example.com/crawler-info)"
            ),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://www.google.com/",
        }

        return HEADERS
