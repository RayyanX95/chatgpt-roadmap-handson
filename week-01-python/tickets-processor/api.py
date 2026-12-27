import json
from contextlib import asynccontextmanager

from classifier import get_classifier
from fastapi import Depends, FastAPI
from models import Classifier, TicketRequest, TriageResponse
from openai import AsyncOpenAI


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.openai = AsyncOpenAI()
    yield
    await app.state.openai.close()


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health_check():
    return {"status": "ok", "code": 200}


@app.post("/triage", status_code=200, response_model=TriageResponse)
async def triage_ticket(
    ticket: TicketRequest, classifier: Classifier = Depends(get_classifier)
):
    result = await classifier(ticket.message, ticket.language)
    data = json.loads(result)

    return TriageResponse(intent=data["intent"], id=ticket.id)
