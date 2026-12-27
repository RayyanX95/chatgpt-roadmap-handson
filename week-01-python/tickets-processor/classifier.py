import logging
import os

from dotenv import load_dotenv
from fastapi import HTTPException, Request
from models import Classifier, Language, TicketIntent
from openai import AsyncOpenAI, OpenAIError
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)
load_dotenv()
model_name = os.environ["OPENAI_MODEL"]


class TicketClassification(BaseModel):
    intent: TicketIntent = Field(
        description=(
            "The primary customer intent:\n"
            "- 'reschedule': User wants to change the date or time of an existing booking.\n"
            "- 'cancel': User wants to terminate a booking, subscription, or order.\n"
            "- 'policy': Questions about terms, rules, eligibility, or cancellation/refund policies.\n"
            "- 'unknown': includes out-of-scope requests."
        )
    )


async def get_classifier(req: Request) -> Classifier:
    client: AsyncOpenAI = req.app.state.openai

    async def classify_ticket(message: str, language: Language) -> str:
        try:
            response = await client.responses.parse(
                model=model_name,
                instructions=(
                    f"Classify the customer support ticket into an intent. "
                    f"The customer's language is {language}. "
                    f"If the intent is unclear, select 'unknown' instead of guessing."
                ),
                input=message,
                text_format=TicketClassification,
            )
            result = response.output_parsed
            if result is None:
                raise ValueError("OpenAI returned no parsed ticket classification")
            return result.model_dump_json()
        except OpenAIError as exc:
            logger.warning(
                "OpenAI classification failed (%s, status=%s)",
                type(exc).__name__,
                getattr(exc, "status_code", "unavailable"),
            )
            raise HTTPException(
                status_code=502, detail="Ticket classification service failed"
            ) from exc

    return classify_ticket
