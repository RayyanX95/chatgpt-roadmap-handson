import asyncio
import json
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

# Loads variables from .env into the system environment
load_dotenv()

from models import Classifier, Language

# Access variables safely (returns None if not found)
openai_api_key = os.getenv("OPENAI_API_KEY")
print("openai_api_key", openai_api_key)


def get_classifier() -> Classifier:
    return classify_ticket


async def classify_ticket(
    message: str,
    language: Language,
) -> str:
    await asyncio.sleep(1)  # Pauses here for 1 second; other tasks can run

    return json.dumps({"intent": "reschedule"})


async def fake_classifier(
    message: str,
    language: Language,
) -> str:
    await asyncio.sleep(1)

    return json.dumps({"intent": "cancel"})
