from solution.retrieval import TicketRetriever

def test_retriever_builds_from_historical_data():
    retriever = TicketRetriever()
    count = retriever.build_index()
    assert count > 0
    results = retriever.search({"subject":"Bill cannot post","description":"old month invoice posting blocked"})
    assert results
    assert all(not str(x.get("ticket_id","")).startswith("T-2") for x in results)
