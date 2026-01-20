from typing import List, Optional

from qdrant_client.models import Filter, FieldCondition, MatchValue

from app.core.embeddings import embed_texts
from app.core.qdrant import get_client, COLLECTION_NAME
from app.models.chunk import StoredChunk
import re
from datetime import datetime




def semantic_search(
    query: str,
    *,
    document_id: Optional[str] = None,
    page_range: tuple[int, int] | None = None,
    date_before: datetime | None = None,
    date_after: datetime | None = None,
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

    if date_before or date_after:
        filtered = []

        for c in chunks:
            dates = extract_dates(c.text)

            for d in dates:
                if date_before and d >= date_before:
                    continue
                if date_after and d <= date_after:
                    continue

                filtered.append(c)
                break

        chunks = filtered


    return chunks


DATE_PATTERNS = [
    r"\b\d{4}-\d{2}-\d{2}\b",
    r"\b\d{1,2}\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b",
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},\s+\d{4}\b",
]


def extract_dates(text: str) -> list[datetime]:
    dates = []

    for pattern in DATE_PATTERNS:
        for match in re.findall(pattern, text):
            try:
                date_str = match if isinstance(match, str) else " ".join(match)
                parsed = datetime.strptime(date_str, "%Y-%m-%d")
                dates.append(parsed)
            except Exception:
                try:
                    parsed = datetime.strptime(date_str, "%d %B %Y")
                    dates.append(parsed)
                except Exception:
                    try:
                        parsed = datetime.strptime(date_str, "%B %d, %Y")
                        dates.append(parsed)
                    except Exception:
                        continue

    return dates
