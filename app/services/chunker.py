import uuid
from typing import List

from app.models.page import DocumentPage
from app.models.chunk import RawChunk
from app.utils.text import split_paragraphs


MAX_CHARS = 1200
OVERLAP_CHARS = 150


def chunk_page(page: DocumentPage) -> List[RawChunk]:
    chunks: List[RawChunk] = []
    buffer: str = ""

    for paragraph in split_paragraphs(page.text):
        if len(buffer) + len(paragraph) > MAX_CHARS:
            chunks.append(
                RawChunk(
                    chunk_id=str(uuid.uuid4()),
                    page_number=page.page_number,
                    text=buffer.strip(),
                )
            )
            buffer = buffer[-OVERLAP_CHARS:]

        buffer += "\n" + paragraph

    if buffer.strip():
        chunks.append(
            RawChunk(
                chunk_id=str(uuid.uuid4()),
                page_number=page.page_number,
                text=buffer.strip(),
            )
        )

    return chunks
