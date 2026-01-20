from pydantic import BaseModel


class DocumentChunk(BaseModel):
    chunk_id: str
    document_id: str
    page_number: int
    text: str


class RawChunk(BaseModel):
    chunk_id: str
    page_number: int
    text: str


class StoredChunk(RawChunk):
    document_id: str
    score: float | None = None
