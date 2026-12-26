from fastapi.testclient import TestClient

from api import app


def test_triage_returns_ticket_id_and_intent():
    with TestClient(app) as client:
        response = client.post(
            "/triage",
            json={"id": 42, "message": "Please reschedule", "language": "en"},
        )

    assert response.status_code == 200
    assert response.json() == {"id": 42, "intent": "reschedule"}
