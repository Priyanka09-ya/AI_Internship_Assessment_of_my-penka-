from solution.data_loader import load_past_tickets, load_module_notes
from solution.utils import write_json, ticket_text

def build_index(past_path="data/tickets/past_tickets.json", out_path="data/index/knowledge_index.json"):
    # Intentionally reads historical tickets only. Practice data is never indexed.
    tickets = load_past_tickets(past_path)
    notes = load_module_notes()
    rows = []
    for item in tickets + notes:
        rows.append({
            "ticket_id": item.get("ticket_id"),
            "module": item.get("module"),
            "text": ticket_text(item),
            "solution": item.get("solution", ""),
            "resolved_by_role": item.get("resolved_by_role", "functional"),
            "error_codes": item.get("error_codes", []),
            "config_keys": item.get("config_keys", []),
        })
    write_json(out_path, rows)
    return len(rows)
