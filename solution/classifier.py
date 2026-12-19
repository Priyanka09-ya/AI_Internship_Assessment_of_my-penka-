
import re
from collections import Counter


MODULE_KEYWORDS = {
    "finance": [
        "invoice", "bill", "payment", "account", "ledger",
        "tax", "gst", "cashbook", "cash book", "bank",
        "statement", "posting", "credit", "reconciliation",
        "financial report"
    ],

    "inventory": [
        "stock", "inventory", "warehouse", "quantity",
        "item", "material", "serial", "expiry", "shelf",
        "store", "count", "carton"
    ],

    "procurement": [
        "purchase", "procurement", "supplier", "purchase order",
        "po", "receiving", "receipt", "buyer", "buying upload",
        "supplier file", "item mapping"
    ],

    "sales": [
        "sales", "customer", "order", "delivery",
        "discount", "price list", "quotation",
        "coupon", "invoice print", "birthday offer"
    ],

    "hr_payroll": [
        "salary", "payroll", "employee", "attendance",
        "leave", "payslip", "pay slip", "timesheet",
        "time sheet", "clock", "bank file",
        "bank preview", "pay date", "payment day",
        "absent", "approved leave"
    ],
}

MODULES = set(MODULE_KEYWORDS) | {"other"}


def _clean(text):
    return re.sub(
        r"[^a-z0-9]+",
        " ",
        str(text or "").lower()
    ).strip()


def classify_ticket(ticket):

    supplied = _clean(ticket.get("module", ""))

    text = _clean(" ".join([
        str(ticket.get("subject", "")),
        str(ticket.get("description", "")),
        str(ticket.get("attachments_text", "") or ""),
    ]))

    scores = Counter()

    # Count matching module keywords.
    for module, words in MODULE_KEYWORDS.items():

        for word in words:

            keyword = _clean(word)

            if keyword and re.search(
                r"\b" + re.escape(keyword) + r"\b",
                text
            ):
                scores[module] += 2 if " " in keyword else 1

    # Give additional weight to HR-related context.
    hr_indicators = [
        "leave", "attendance", "timesheet",
        "time sheet", "employee", "payroll",
        "payslip", "approved leave"
    ]

    if any(
        re.search(r"\b" + re.escape(word) + r"\b", text)
        for word in hr_indicators
    ):
        scores["hr_payroll"] += 3

    # Give additional weight to supplier and purchasing context.
    procurement_indicators = [
        "supplier file", "buying upload",
        "purchase order", "item mapping"
    ]

    if any(
        re.search(r"\b" + re.escape(word) + r"\b", text)
        for word in procurement_indicators
    ):
        scores["procurement"] += 3

    # Supplied module acts only as a small supporting hint.
    if supplied in MODULES and supplied != "other":
        scores[supplied] += 0.5

    if not scores:
        return supplied if supplied in MODULES else "other"

    return scores.most_common(1)[0][0]


def is_clear(ticket):

    text = " ".join(
        str(ticket.get(k, "") or "")
        for k in (
            "subject",
            "description",
            "attachments_text"
        )
    )

    lowered = text.lower()

    words = re.findall(r"\b[\w-]+\b", text)

    # Tickets with missing essential information.
    missing_information = [
        "don't have an example",
        "do not have an example",
        "no example",
        "without an example",
        "don't have our matching number",
        "do not have our matching number",
        "matching number is missing",
        "example is not available",
        "details are not available",
        "don't have the details",
        "do not have the details",
        "not sure which record",
        "record reference is missing"
    ]

    if any(
        phrase in lowered
        for phrase in missing_information
    ):
        return False

    if len(words) < 7:
        return False

    vague_phrases = [
        "not working",
        "does not work",
        "doesn't work",
        "help",
        "issue",
        "problem",
        "wrong",
        "urgent",
        "pls",
        "please check"
    ]

    if any(
        phrase in lowered
        for phrase in vague_phrases
    ) and len(words) < 14:
        return False

    return True
