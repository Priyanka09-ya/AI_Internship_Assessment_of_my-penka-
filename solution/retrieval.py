
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from solution.data_loader import load_past_tickets, load_module_notes
from solution.utils import ticket_text
from solution.classifier import classify_ticket


class TicketRetriever:
    def __init__(self, past_path="data/tickets/past_tickets.json"):
        self.past_path = past_path
        self.documents = []
        self.vectorizer = None
        self.matrix = None

    def build_index(self):
        self.documents = (
            load_past_tickets(self.past_path)
            + load_module_notes()
        )

        texts = [ticket_text(doc) for doc in self.documents]

        if not texts:
            self.vectorizer = None
            self.matrix = None
            return 0

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True,
            token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z0-9_-]+\b"
        )

        self.matrix = self.vectorizer.fit_transform(texts)

        return len(self.documents)

    def search(self, ticket, top_k=5):
        if self.matrix is None:
            self.build_index()

        if self.matrix is None or not self.documents:
            return []

        # Identify the ticket's predicted module
        target_module = classify_ticket(ticket)

        # Keep only documents belonging to the same module
        matching_indices = [
            index
            for index, doc in enumerate(self.documents)
            if str(doc.get("module", "")).strip().lower()
            == target_module
        ]

        if not matching_indices:
            return []

        query = ticket_text(ticket)
        vector = self.vectorizer.transform([query])

        # Calculate similarity only for matching-module documents
        module_matrix = self.matrix[matching_indices]
        scores = cosine_similarity(vector, module_matrix).ravel()

        ranked = scores.argsort()[::-1][:top_k]

        results = []

        for position in ranked:
            if scores[position] <= 0:
                continue

            original_index = matching_indices[int(position)]
            doc = self.documents[original_index]

            results.append({
                "ticket_id": doc.get("ticket_id"),
                "module": doc.get("module"),
                "score": round(float(scores[position]), 4),
                "solution": doc.get("solution", ""),
                "resolved_by_role": doc.get(
                    "resolved_by_role", "functional"
                ),
            })

        return results
