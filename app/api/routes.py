from fastapi import APIRouter, Query

from app.api.schemas import IngestResponse, SearchResponse, SearchResponseItem
from app.models.conversation import ConversationRequest, AssistantResponse
from app.services.conversation_service import converse
from app.services.ingest_service import ingest_document
from app.services.search_service import semantic_search

router = APIRouter()


@router.post("/ingest", response_model=IngestResponse)
def ingest(pdf_path: str) -> IngestResponse:
    result = ingest_document(pdf_path)
    return IngestResponse(**result)

@router.post("/chat", response_model=AssistantResponse)
def chat(request: ConversationRequest) -> AssistantResponse:
    return converse(request.messages)

@router.get("/search", response_model=SearchResponse)
def search(
    q: str = Query(..., min_length=1),
    document_id: str | None = None,
    limit: int = Query(5, ge=1, le=20),
) -> SearchResponse:
    chunks = semantic_search(
        query=q,
        document_id=document_id,
        limit=limit,
    )

    return SearchResponse(
        results=[
            SearchResponseItem(
                document_id=c.document_id,
                page_number=c.page_number,
                text=c.text,
            )
            for c in chunks
        ]
    )

@router.post("/query")
def query(payload: QueryRequest):
    results = semantic_search(
        query=payload.query,
        page_range=tuple(payload.filters.page_range)
        if payload.filters and payload.filters.page_range
        else None,
    )

