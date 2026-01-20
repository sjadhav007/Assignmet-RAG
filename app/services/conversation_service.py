from typing import List

from app.models.conversation import (
    Message,
    AssistantResponse,
    Citation,
)
from app.services.search_service import semantic_search
import logging

logger = logging.getLogger(__name__)

MAX_CHUNKS_FOR_ANSWER = 2
MAX_CHARS_PER_CHUNK = 300


def _build_query(messages: List[Message]) -> str:
    user_messages = [m.content for m in messages if m.role == "user"]
    return " ".join(user_messages[-2:])


def converse(messages: List[Message]) -> AssistantResponse:
    query = _build_query(messages)

    logger.info("Conversation query constructed: %s", query)

    chunks = semantic_search(query=query, limit=5)

    logger.info(
        "Semantic search returned %d chunks",
        len(chunks),
    )

    selected = chunks[:MAX_CHUNKS_FOR_ANSWER]

    answer, citations = summarize_with_citations(selected)

    pages = [c.page_number for c in selected]
    logger.info(
        "Summarized answer composed using pages: %s",
        pages,
    )

    total_instances = len(chunks)
    pages_referenced = sorted({c.page_number for c in selected})

    logger.info(
        "Total instances: %d, Pages referenced: %s",
        total_instances,
        pages_referenced,
    )

    return AssistantResponse(
        answer=answer,
        citations=citations,
        total_instances=total_instances,
        pages_referenced=pages_referenced,
    )



def summarize_with_citations(chunks) -> tuple[str, list[Citation]]:
    summary_lines = []
    citations = []

    for c in chunks:
        sentence = c.text.strip().split(".")[0]
        sentence = sentence[:250].strip()

        summary_lines.append(
            f"According to page {c.page_number}, {sentence}."
        )

        citations.append(
            Citation(
                page_number=c.page_number,
                text=sentence,
                score=c.score,
            )
        )

    summary = " ".join(summary_lines)

    return summary, citations
