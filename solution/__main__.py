import argparse
import json
from pathlib import Path
from solution.indexer import build_index
from solution.engine import TicketAssistant
from solution.evaluation import evaluate_file

def main():
    parser = argparse.ArgumentParser(description="AI Support Ticket Assistant")
    sub = parser.add_subparsers(dest="command", required=True)

    p_index = sub.add_parser("index")
    p_index.add_argument("--past", default="data/tickets/past_tickets.json")
    p_index.add_argument("--out", default="data/index/knowledge_index.json")

    p_predict = sub.add_parser("predict")
    p_predict.add_argument("--input", default="data/tickets/practice_tickets.json")
    p_predict.add_argument("--out", default="submission/predictions.json")

    p_eval = sub.add_parser("evaluate")
    p_eval.add_argument("--gold", default="data/tickets/practice_tickets.json")
    p_eval.add_argument("--out", default="submission/metrics.json")

    args = parser.parse_args()
    if args.command == "index":
        count = build_index(args.past, args.out)
        print(f"Indexed {count} historical tickets.")
    elif args.command == "predict":
        assistant = TicketAssistant()
        records = assistant.predict_file(args.input, args.out)
        print(f"Saved {len(records)} predictions to {args.out}")
    elif args.command == "evaluate":
        result = evaluate_file(args.gold, args.out)
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
