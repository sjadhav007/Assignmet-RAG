import logging
from typing import List

import pdfplumber

from app.models.page import DocumentPage

logger = logging.getLogger(__name__)


def extract_pages(pdf_path: str) -> List[DocumentPage]:
    pages: List[DocumentPage] = []

    try:
        with pdfplumber.open(pdf_path) as pdf:
            for index, page in enumerate(pdf.pages, start=1):
                text = page.extract_text() or ""
                pages.append(
                    DocumentPage(
                        page_number=index,
                        text=text.strip(),
                    )
                )
    except Exception:
        logger.exception("Failed to parse PDF: %s", pdf_path)
        raise

    return pages
