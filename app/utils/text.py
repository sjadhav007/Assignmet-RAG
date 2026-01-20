import re
from typing import List


PARAGRAPH_SPLIT_PATTERN = re.compile(r"\n\s*\n+")


def split_paragraphs(text: str) -> List[str]:
    if not text:
        return []

    paragraphs = PARAGRAPH_SPLIT_PATTERN.split(text)
    return [p.strip() for p in paragraphs if p.strip()]
