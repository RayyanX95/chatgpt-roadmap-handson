import asyncio
import os

import httpx
from dotenv import load_dotenv

# Loads variables from .env into the system environment
load_dotenv()

model_name = os.getenv("OPENAI_MODEL")
print("model_name", model_name)


class APIClient:
    def __init__(self, base_url, token) -> None:
        # Initialize once with shared headers, timeouts, and connection limits
        self.client = httpx.AsyncClient(
            base_url=base_url,
            headers={"Authorization": f"Bearer {token}"},
            timeout=httpx.Timeout(10.0),
        )

    async def fetch(self, endpoint: str):
        response = await self.client.get(endpoint)
        response.raise_for_status()
        return response.json()

    async def close(self):
        await self.client.aclose()
