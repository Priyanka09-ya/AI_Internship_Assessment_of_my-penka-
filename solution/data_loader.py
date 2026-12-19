from pathlib import Path
from solution.utils import read_json

def load_past_tickets(path="data/tickets/past_tickets.json"):
    data = read_json(path, default=[])
    if not isinstance(data, list):
        raise ValueError("past_tickets.json must contain a JSON list")
    return data

def load_module_notes(folder="data/modules"):
    notes = []
    path = Path(folder)
    if not path.exists():
        return notes
    for file in sorted(path.glob("*.txt")):
        notes.append({
            "ticket_id": f"MOD-{file.stem.upper()}",
            "module": file.stem.lower(),
            "subject": file.stem.replace("_", " "),
            "description": file.read_text(encoding="utf-8"),
            "solution": file.read_text(encoding="utf-8"),
            "resolved_by_role": "functional",
        })
    return notes
