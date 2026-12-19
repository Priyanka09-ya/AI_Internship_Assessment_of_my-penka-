from solution.classifier import classify_ticket, is_clear

def test_finance_classification():
    assert classify_ticket({"subject":"Invoice payment failed","description":"bank posting error"}) == "finance"

def test_inventory_classification():
    assert classify_ticket({"subject":"Serial number missing","description":"inventory upload strips leading zeroes"}) == "inventory"

def test_short_ticket_not_clear():
    assert is_clear({"subject":"Help","description":"not working"}) is False
