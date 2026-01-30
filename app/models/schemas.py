from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional


class CrawlRequest(BaseModel):
    
    url: HttpUrl


class ContentItem(BaseModel):
    
    tag: str
    text: str


class CrawlResponse(BaseModel):
    
    url: str
    title: Optional[str] = None
    meta_description: Optional[str] = None
    content: List[ContentItem] = []
