from typing import List, Optional

from qdrant_client.models import Filter, FieldCondition, MatchValue

from app.core.embeddings import embed_texts
from app.core.qdrant import get_client, COLLECTION_NAME
from app.models.chunk import StoredChunk


def semantic_search(
    query: str,
    *,
    document_id: Optional[str] = None,
    page_range: tuple[int, int] | None = None,
    limit: int = 5,
) -> List[StoredChunk]:

    if not query:
        return []

    query_vector = embed_texts([query])[0]

    query_filter = None
    if document_id:
        query_filter = Filter(
            must=[
                FieldCondition(
                    key="document_id",
                    match=MatchValue(value=document_id),
                )
            ]
        )

    client = get_client()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        prefetch=[],
        query=query_vector,
        query_filter=query_filter,
        limit=limit,
    )

    chunks = []

    for point in results.points:
        payload = point.payload or {}
        chunks.append(
            StoredChunk(
                **payload,
                score=point.score,
            )
        )

    if page_range:
        start, end = page_range
        chunks = [
            c for c in chunks
            if start <= c.page_number <= end
        ]

    return chunks


