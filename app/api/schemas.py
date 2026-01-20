from typing import List, Optional
from pydantic import BaseModel


class IngestResponse(BaseModel):
    document_id: str
    total_pages: int
    total_chunks: int


class SearchResponseItem(BaseModel):
    document_id: str
    page_number: int
    text: str


class SearchResponse(BaseModel):
    results: List[SearchResponseItem]
