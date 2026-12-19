from sklearn.metrics import f1_score
from solution.utils import read_json, write_json
from solution.engine import TicketAssistant

def _safe_f1(y_true, y_pred):
    return round(float(f1_score(y_true, y_pred, average="macro", zero_division=0)), 4)

def evaluate_file(gold_path="data/tickets/practice_tickets.json", out_path="submission/metrics.json"):
    rows = read_json(gold_path)
    assistant = TicketAssistant()
    assistant.build_knowledge_base()
    predictions = [assistant.analyze_ticket(row.get("input", row)) for row in rows]
    gold = [row.get("gold", {}) for row in rows]

    solv_true = [bool(x.get("solvable_by_ai")) for x in gold]
    solv_pred = [bool(x.get("solvable_by_ai")) for x in predictions]
    clear_true = [bool(x.get("is_clear")) for x in gold]
    clear_pred = [bool(x.get("is_clear")) for x in predictions]
    tech_true = [bool(x.get("requires_technical_team")) for x in gold]
    tech_pred = [bool(x.get("requires_technical_team")) for x in predictions]
    mod_true = [x.get("module", "other") or "other" for x in gold]
    mod_pred = [x.get("predicted_module", "other") or "other" for x in predictions]

    citation_hits = 0
    for row, pred in zip(rows, predictions):
        expected = set(row.get("gold", {}).get("relevant_source_ids", []))
        actual = {x["ticket_id"] for x in pred.get("similar_tickets", []) if x.get("ticket_id")}
        if expected and expected.intersection(actual):
            citation_hits += 1
        elif not expected and not actual:
            citation_hits += 1

    result = {
        "schema_version": "1.0",
        "candidate_name": "AI Support Ticket Assistant",
        "dataset": "practice_tickets.json",
        "n_tickets": len(rows),
        "metrics": {
            "solvability_accuracy": round(sum(a == b for a, b in zip(solv_true, solv_pred)) / max(1, len(rows)), 4),
            "clarity_f1": _safe_f1(clear_true, clear_pred),
            "technical_routing_f1": _safe_f1(tech_true, tech_pred),
            "module_macro_f1": _safe_f1(mod_true, mod_pred),
            "citation_hit_rate": round(citation_hits / max(1, len(rows)), 4),
            "avg_cost_usd_per_ticket": 0.0,
            "avg_processing_time_ms": round(sum(x["processing_time_ms"] for x in predictions) / max(1, len(predictions)), 2),
        }
    }
    write_json(out_path, result)
    return result
