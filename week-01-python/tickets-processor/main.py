from models import TicketRequest

english_ticket = """
{
    "id": 1,
    "message": "I want to cancel my subscription"
}
"""

arabic_ticket = """
{
    "id": 2,
    "message": "عايز ألغي اشتراكي",
    "language": "ar"
}
"""

import json

en_tick = json.loads(english_ticket)  # json to dict
print(en_tick["message"])
ar_tick = json.loads(arabic_ticket)  # json to dict
print(ar_tick["message"])


def parse_ticket(raw_ticket: str):

    try:
        ticket = TicketRequest.model_validate_json(raw_ticket)
        print(ticket.message)
        return ticket
    except ValueError as e:
        print(f"Validation error: {e}")
