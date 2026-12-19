from solution.engine import TicketAssistant

_assistant = None

def get_assistant():
    global _assistant
    if _assistant is None:
        _assistant = TicketAssistant()
        _assistant.build_knowledge_base()
    return _assistant

def analyze(ticket):
    return get_assistant().analyze_ticket(ticket)
