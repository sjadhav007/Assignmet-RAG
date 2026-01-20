import uuid
import logging
from typing import List

from app.services.pdf_parser import extract_pages
from app.services.chunking_service import chunk_document
from app.core.embeddings import embed_texts
from app.core.qdrant import get_client, ensure_collection, COLLECTION_NAME
from app.models.chunk import RawChunk, StoredChunk


logger = logging.getLogger(__name__)


def ingest_document(pdf_path: str) -> dict:
    document_id = str(uuid.uuid4())

    logger.info("Starting ingestion: %s", document_id)

    pages = extract_pages(pdf_path)
    chunks = chunk_document(pages)

    texts = [c.text for c in chunks]
    vectors = embed_texts(texts)

    client = get_client()
    ensure_collection(client)

    points = []
    for chunk, vector in zip(chunks, vectors):
        enriched = DocumentChunk(
            chunk_id=chunk.chunk_id,
            document_id=document_id,
            page_number=chunk.page_number,
            text=chunk.text,
        )

        points.append(
            {
                "id": enriched.chunk_id,
                "vector": vector,
                "payload": enriched.model_dump(),
            }
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
    )

    logger.info(
        "Ingestion completed: %s | pages=%d | chunks=%d",
        document_id,
        len(pages),
        len(chunks),
    )

    return {
        "document_id": document_id,
        "total_pages": len(pages),
        "total_chunks": len(chunks),
    }
