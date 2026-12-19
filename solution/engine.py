
import time

from solution.classifier import classify_ticket, is_clear
from solution.retrieval import TicketRetriever
from solution.utils import read_json, write_json


TECH_ROLES = {"developer", "technical", "engineering"}


# Sensitive operations that always require human verification
HIGH_RISK_KEYWORDS = [
    "unauthorized",
    "wrong bank account",
    "incorrect bank account",
    "salary reversal",
    "reverse salary",
    "reverse payment",
    "reverse the transaction",
    "payment reversal",
    "bank account changed",
    "modify payroll",
    "modify the payroll",
    "payroll records",
    "salary transferred",
    "salary was transferred",
    "authorize the new payment",
    "authorize payment",
    "bank confirmation",
    "missing bank confirmation",
    "security breach",
    "financial fraud",
    "suspected fraud",
    "fraud",
    "unauthorized transaction",
]


def requires_human_review(ticket):
    text = (
        str(ticket.get("subject", "")) + " " +
        str(ticket.get("description", ""))
    ).lower()

    return any(keyword in text for keyword in HIGH_RISK_KEYWORDS)


class TicketAssistant:

    def __init__(self, retriever=None):
        self.retriever = retriever or TicketRetriever()
        self.is_indexed = False

    def build_knowledge_base(self):
        total = self.retriever.build_index()
        self.is_indexed = True
        return total

    def analyze_ticket(self, ticket):

        start = time.perf_counter()

        if not self.is_indexed:
            self.build_knowledge_base()

        # Step 1: Classify ticket
        module = classify_ticket(ticket)

        # Step 2: Check clarity
        clear = is_clear(ticket)

        # Step 3: Check sensitive operations
        human_review = requires_human_review(ticket)

        # Step 4: Search historical tickets
        similar = self.retriever.search(ticket, top_k=5)

        useful = [
            x for x in similar
            if x["score"] >= 0.12
        ]

        best = useful[0] if useful else None

        # Step 5: Check technical requirement
        requires_technical = bool(
            best and best.get("resolved_by_role") in TECH_ROLES
        )

        # Step 6: Determine AI solvability
        solvable = bool(
            best and best.get("solution")
        )

        confidence = round(
            min(0.99, (best["score"] if best else 0.0) * 1.5),
            2
        )

        # Step 7: Generate response
        if human_review:

            response = (
                "This ticket involves a sensitive financial operation. "
                "Human verification and authorization are required before "
                "reversing payments or modifying payroll records. "
                "Please forward this ticket to the authorized "
                "Payroll / Finance Support Team."
            )

            solvable = False

        elif not clear:

            response = (
                "Please share the exact error message/code, affected "
                "record or transaction ID, steps followed, and a "
                "screenshot or sample file."
            )

            solvable = False

        elif not best:

            response = (
                "No sufficiently similar documented case was found. "
                "This ticket requires human support investigation. "
                "Please collect the relevant record reference, date, "
                "filters and supporting evidence. "
                "Do not change posted data based on a guess."
            )

            solvable = False

        elif requires_technical:

            response = (
                "This case requires technical investigation. "
                "Please send it to the technical support team with "
                "the error details and supporting evidence. "
                "Developer-only repair steps are withheld."
            )

            solvable = False

        else:

            response = best["solution"]

        # Step 8: Escalation decision
        escalation_required = (
            human_review
            or not clear
            or not solvable
            or requires_technical
        )

        # Step 9: Assign responsible team
        if human_review:

            assigned_team = "Payroll / Finance Support Team"

        elif requires_technical:

            assigned_team = "Technical Support Team"

        elif escalation_required:

            assigned_team = "Human Support Team"

        else:

            assigned_team = "AI Support Assistant"

        # Step 10: Final status
        if escalation_required:
            status = "Escalation Required"
        else:
            status = "Resolved by AI"

        elapsed = round(
            (time.perf_counter() - start) * 1000,
            2
        )

        # Step 11: Return prediction
        return {

            "ticket_id": ticket.get("ticket_id"),

            "predicted_module": module,

            "is_clear": clear,

            "solvable_by_ai": solvable,

            "requires_technical_team": requires_technical,

            "requires_human_review": human_review,

            "escalation_required": escalation_required,

            "assigned_team": assigned_team,

            "status": status,

            "confidence": confidence,

            "suggested_response": response,

            "similar_tickets": [
                {
                    "ticket_id": x["ticket_id"],
                    "similarity": x["score"],
                    "module": x["module"]
                }
                for x in useful
            ],

            "processing_time_ms": elapsed,
        }

    def predict_file(self, input_path, output_path):

        data = read_json(input_path)

        predictions = []

        for row in data:

            ticket = row.get("input", row)

            predictions.append(
                self.analyze_ticket(ticket)
            )

        write_json(output_path, predictions)

        return predictions
