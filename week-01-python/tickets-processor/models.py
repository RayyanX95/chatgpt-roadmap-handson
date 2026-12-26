from collections.abc import Awaitable, Callable
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, PositiveInt

Language = Literal["ar", "en"]

Classifier = Callable[[str, Language], Awaitable[str]]


class TicketCreate(BaseModel):
    message: str = Field(min_length=1)
    language: Language
    # Reject input containing fields not defined in the model.
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class TicketRequest(TicketCreate):
    id: PositiveInt


TicketIntent = Literal["cancel", "policy", "reschedule", "unknown"]


class TriageResponse(BaseModel):
    id: PositiveInt
    intent: TicketIntent
