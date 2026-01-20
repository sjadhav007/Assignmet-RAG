from fastapi import APIRouter, Query

from app.api.schemas import IngestResponse, SearchResponse, SearchResponseItem
from app.models.conversation import ConversationRequest, AssistantResponse
from app.services.conversation_service import converse
from app.services.ingest_service import ingest_document
from app.services.search_service import semantic_search
from app.services.document_service import list_documents, document_stats
from datetime import datetime


router = APIRouter()


@router.post("/ingest", response_model=IngestResponse)
def ingest(pdf_path: str) -> IngestResponse:
    result = ingest_document(pdf_path)
    return IngestResponse(**result)

@router.post("/chat", response_model=AssistantResponse)
def chat(request: ConversationRequest) -> AssistantResponse:
    return converse(request.messages)

def search(
        q: str = Query(..., min_length=1),
        document_id: str | None = None,
        page_start: int | None = Query(None, ge=1),
        page_end: int | None = Query(None, ge=1),
        date_before: str | None = None,
        date_after: str | None = None,
        limit: int = Query(5, ge=1, le=20),
    ):

    before = datetime.fromisoformat(date_before) if date_before else None
    after = datetime.fromisoformat(date_after) if date_after else None


    chunks = semantic_search(
        query=q,
        document_id=document_id,
        page_range=(page_start, page_end)
        if page_start and page_end
        else None,
        date_before=before,
        date_after=after,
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

# @router.post("/query")
# def query(payload: QueryRequest):
#     results = semantic_search(
#         query=payload.query,
#         page_range=tuple(payload.filters.page_range)
#         if payload.filters and payload.filters.page_range
#         else None,
#     )

@router.get("/documents")
def get_documents():
    return {"documents": list_documents()}


@router.get("/documents/{doc_id}/stats")
def get_document_stats(doc_id: str):
    return document_stats(doc_id)


