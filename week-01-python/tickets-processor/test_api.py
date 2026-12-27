from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from fastapi.testclient import TestClient
from openai import OpenAIError

from api import app
from classifier import TicketClassification


@pytest.fixture
def triage(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with TestClient(app) as client:
        parse = AsyncMock()
        monkeypatch.setattr(app.state.openai.responses, "parse", parse)
        yield client, parse


def test_triage_returns_ticket_id_and_intent(triage):
    client, parse = triage
    parse.return_value = SimpleNamespace(
        output_parsed=TicketClassification(intent="reschedule")
    )
    response = client.post(
        "/triage",
        json={"id": 42, "message": "Please reschedule", "language": "en"},
    )

    parse.assert_awaited_once()
    assert response.status_code == 200
    assert response.json() == {"id": 42, "intent": "reschedule"}


def test_triage_hides_openai_error_details(triage, caplog):
    client, parse = triage
    parse.side_effect = OpenAIError("sensitive provider details")
    response = client.post(
        "/triage",
        json={"id": 42, "message": "Please reschedule", "language": "en"},
    )

    assert "sensitive provider details" not in caplog.text
    assert "OpenAIError" in caplog.text
    assert response.status_code == 502
    assert response.json() == {"detail": "Ticket classification service failed"}


def test_client_uses_api_key_from_environment(triage):
    assert app.state.openai.api_key == "test-key"
