# Legal RAG System (FastAPI + Qdrant)

A production-ready Retrieval-Augmented Generation (RAG) backend for querying legal PDF documents.  
The system ingests multi-page PDFs, performs page-aware chunking, stores embeddings in a vector database, and supports semantic search with filters, summarization, and citations.

---

## Architecture Overview

- **Ingestion**
  - Multi-page PDF parsing
  - Page number preservation
  - Paragraph-aware chunking
  - Embedding generation
  - Storage in Qdrant with metadata

- **Retrieval**
  - Semantic vector search
  - Page range filtering
  - Date / deadline filtering (best-effort, regex-based)
  - Confidence scores from vector similarity

- **Answering**
  - Extractive summarization
  - Explicit page-level citations
  - Deterministic, hallucination-free responses

---

## Core Features

### Document Ingestion
- Parses PDF documents with page awareness
- Extracts text while preserving page numbers
- Chunks text respecting paragraph boundaries
- Stores chunks with metadata in Qdrant

### Query Engine
- Accepts natural language queries
- Returns:
  - Exact text passages
  - Page numbers
  - Chunk IDs
  - Confidence scores
- Supports filters:
  - Page range (e.g. pages 1–10)
  - Date / deadline filters (before / after)

### Summarization
- Produces concise, analytical summaries
- Grounded strictly in retrieved passages
- Includes citations such as “According to page X…”

---

## API Endpoints

### POST `/ingest`
Upload and process a PDF document.

**Response**
```json
{
  "document_id": "uuid",
  "total_pages": 26,
  "total_chunks": 49
}
````

---

### POST `/query`

Query documents with optional filters.

**Request**

```json
{
  "query": "string",
  "filters": {
    "page_range": [1, 10],
    "date_before": "2025-04-24",
    "date_after": "2024-01-01"
  }
}
```

**Response**

```json
{
  "answer": "summarized response with citations",
  "passages": [
    {
      "text": "exact passage text",
      "page": 5,
      "chunk_id": "xxx",
      "score": 0.89
    }
  ],
  "total_instances": 3,
  "pages_referenced": [5, 12, 23]
}
```

---

### GET `/documents`

List all ingested documents.

---

### GET `/documents/{doc_id}/stats`

Return document statistics:

* total pages
* total chunks
* list of pages

---

## Design Notes

* **Extractive summarization** was chosen to ensure determinism and avoid hallucinations.
* **Date filtering** is best-effort and regex-based to avoid false precision in legal text.
* Tables, charts, and figures are handled via their surrounding textual descriptions.
* The architecture allows LLM-based generation to be added later without refactoring core logic.

---

## Tech Stack

* Python 3.11
* FastAPI
* Qdrant
* Sentence-Transformers
* Pydantic
* uv (dependency management)

---

## Development Process

The repository maintains a clean, incremental Git history reflecting:

* Feature-based development
* Bug fixes and refinements
* Transparent iteration without history rewriting

