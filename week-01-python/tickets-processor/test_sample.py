from main import TicketRequest, parse_ticket


def test_valid_english_ticket():
    raw_ticket = """
    {
        "id": 1,
        "message": "I want to cancel my subscription",
        "language": "en"
    }
    """

    ticket = parse_ticket(raw_ticket)

    assert isinstance(ticket, TicketRequest)
    assert ticket.id == 1
    assert ticket.message == "I want to cancel my subscription"
    assert ticket.language == "en"
    assert ticket != ""
