import re


class RAGAgent:

    def __init__(self, document_store=None):
        self.document_store = document_store

        self.stop_words = {
            "the", "is", "are", "and", "or", "of",
            "in", "on", "for", "to", "a", "an",
            "does", "do", "did", "what", "how",
            "with", "by", "from", "was", "were"
        }

    def get_keywords(self, text):

        words = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

        return {
            word for word in words
            if word not in self.stop_words and len(word) > 1
        }

    def run(self, input_data):

        query = input_data.get("query", "").strip()

        documents = input_data.get(
            "documents",
            input_data.get("pages", [])
        )

        source_name = input_data.get("source", "Uploaded PDF")

        if not query:
            raise ValueError("Search query is required")

        if self.document_store is not None:

            results = self.document_store.search(query)

        else:

            if not isinstance(documents, list) or not documents:
                raise ValueError("No documents available for retrieval")

            query_words = self.get_keywords(query)

            if not query_words:
                raise ValueError("Query must contain meaningful keywords")

            results = []

            for document in documents:

                if not isinstance(document, dict):
                    continue

                text = document.get("text", "")

                if not isinstance(text, str) or not text.strip():
                    continue

                text_words = self.get_keywords(text)

                matched_words = query_words.intersection(text_words)

                if matched_words:

                    score = len(matched_words) / len(query_words)

                    results.append({
                        "text": text,
                        "source": document.get("source", source_name),
                        "page": document.get(
                            "page",
                            document.get("page_number", 0)
                        ),
                        "score": round(score, 3),
                        "matched_terms": list(matched_words)
                    })

            results.sort(
                key=lambda item: item["score"],
                reverse=True
            )

        evidence = []

        for result in results[:5]:

            evidence.append({
                "text": result.get("text", ""),
                "source": result.get("source", source_name),
                "page": result.get("page", 0),
                "score": result.get("score", 0),
                "matched_terms": result.get("matched_terms", [])
            })

        return {
            "query": query,
            "evidence": evidence,
            "evidence_count": len(evidence),
            "status": "completed"
        }