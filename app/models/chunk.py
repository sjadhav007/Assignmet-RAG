from pydantic import BaseModel


class DocumentChunk(BaseModel):
    chunk_id: str
    page_number: int
    text: str
