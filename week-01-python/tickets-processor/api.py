import json

from fastapi import Depends, FastAPI

from classifier import fake_classifier, get_classifier
from models import Classifier, TicketRequest, TriageResponse

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok", "code": 200}


# app.dependency_overrides[get_classifier] = lambda: fake_classifier
# Equivalent to:
# def get_fake_classifier():
#     return fake_classifier


@app.post("/triage", status_code=200, response_model=TriageResponse)
async def triage_ticket(
    ticket: TicketRequest, classifier: Classifier = Depends(get_classifier)
):
    result = await classifier(ticket.message, ticket.language)
    data = json.loads(result)

    return TriageResponse(intent=data["intent"], id=ticket.id)


# app.dependency_overrides.clear()
