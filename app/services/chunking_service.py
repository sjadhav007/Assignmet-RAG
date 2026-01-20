from typing import List

from app.models.page import DocumentPage
from app.models.chunk import DocumentChunk
from app.services.chunker import chunk_page


def chunk_document(pages: List[DocumentPage]) -> List[DocumentChunk]:
    chunks: List[DocumentChunk] = []

    for page in pages:
        chunks.extend(chunk_page(page))

    return chunks
