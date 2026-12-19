from solution.engine import TicketAssistant

def test_engine_returns_required_fields():
    assistant = TicketAssistant()
    result = assistant.analyze_ticket({
        "ticket_id":"TEST-1","module":"finance",
        "subject":"Cancelled payments in cash book",
        "description":"How can I show cancelled payments for review in the cash book?"
    })
    for key in ("predicted_module","is_clear","solvable_by_ai","requires_technical_team","confidence","suggested_response","similar_tickets"):
        assert key in result
