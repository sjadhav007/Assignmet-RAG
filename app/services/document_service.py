from collections import defaultdict

from app.core.qdrant import get_client, COLLECTION_NAME


def list_documents() -> list[str]:
    client = get_client()

    docs = set()
    offset = None

    while True:
        points, offset = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=100,
            offset=offset,
        )

        for p in points:
            if p.payload and "document_id" in p.payload:
                docs.add(p.payload["document_id"])

        if offset is None:
            break

    return sorted(docs)


def document_stats(document_id: str) -> dict:
    client = get_client()

    pages = set()
    chunks = 0
    offset = None

    while True:
        points, offset = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=100,
            offset=offset,
            with_payload=True,
        )

        for p in points:
            payload = p.payload or {}
            if payload.get("document_id") == document_id:
                chunks += 1
                pages.add(payload.get("page_number"))

        if offset is None:
            break

    return {
        "document_id": document_id,
        "total_chunks": chunks,
        "total_pages": len(pages),
        "pages": sorted(pages),
    }
