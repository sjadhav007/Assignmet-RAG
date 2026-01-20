from typing import Literal
from pydantic import BaseModel


Role = Literal["user", "assistant"]


class Message(BaseModel):
    role: Role
    content: str


class ConversationRequest(BaseModel):
    messages: list[Message]


class Citation(BaseModel):
    page_number: int
    text: str
    score: float | None = None


class AssistantResponse(BaseModel):
    answer: str
    citations: list[Citation]
    total_instances: int
    pages_referenced: list[int]
