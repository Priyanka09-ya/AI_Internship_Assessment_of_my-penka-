import json
from pathlib import Path

def read_json(path, default=None):
    path = Path(path)
    if not path.exists():
        if default is not None:
            return default
        raise FileNotFoundError(f"File not found: {path}")
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def ticket_text(ticket):
    fields = [
        ticket.get("subject", ""),
        ticket.get("description", ""),
        ticket.get("attachments_text", "") or "",
    ]
    return " ".join(str(x) for x in fields if x).strip()
