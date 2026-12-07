import re


class VerificationAgent:

    def __init__(self):
        self.stop_words = {
            "the", "is", "are", "was", "were", "and",
            "or", "of", "in", "on", "for", "to",
            "a", "an", "does", "do", "did", "what",
            "how", "with", "by", "from", "about",
            "company", "companies"
        }

    def get_keywords(self, text):
        words = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

        return {
            word for word in words
            if word not in self.stop_words and len(word) > 2
        }

    def run(self, input_data):

        answers = input_data.get("answers", [])

        if not isinstance(answers, list):
            raise ValueError("Answers must be a list")

        verified_results = []

        for answer in answers:

            if not isinstance(answer, dict):
                raise ValueError("Each answer must be a dictionary")

            question = answer.get("question", "")
            response = answer.get("answer", "")
            evidence = answer.get("evidence", [])

            issues = []
            relevance_score = 0
            matched_keywords = []

            if not isinstance(response, str) or not response.strip():
                issues.append("Answer is missing")

            if not isinstance(evidence, list) or not evidence:
                issues.append("Evidence is missing")

            else:
                valid_evidence = []

                for item in evidence:

                    if not isinstance(item, dict):
                        issues.append("Invalid evidence format")
                        continue

                    evidence_text = (
                        item.get("text") or item.get("content", "")
                    )

                    evidence_source = (
                        item.get("source") or item.get("url", "")
                    )

                    if not isinstance(evidence_text, str) or not evidence_text.strip():
                        issues.append("Evidence text is missing")
                        continue

                    if not isinstance(evidence_source, str) or not evidence_source.strip():
                        issues.append("Evidence source is missing")
                        continue

                    page = item.get("page")

                    if page is not None and (
                        not isinstance(page, int)
                        or isinstance(page, bool)
                        or page < 1
                    ):
                        issues.append("Invalid evidence page number")
                        continue

                    valid_evidence.append(evidence_text)

                if valid_evidence:
                    question_keywords = self.get_keywords(question)

                    evidence_text = " ".join(valid_evidence)
                    evidence_keywords = self.get_keywords(evidence_text)

                    if question_keywords:
                        matched_keywords = sorted(
                            question_keywords.intersection(evidence_keywords)
                        )

                        relevance_score = round(
                            len(matched_keywords) / len(question_keywords) * 100,
                            2
                        )

                        if relevance_score < 20:
                            issues.append(
                                "Evidence may not be relevant to the question"
                            )
                    else:
                        issues.append(
                            "Question does not contain meaningful keywords"
                        )

            verified = len(issues) == 0

            verified_results.append({
                "question": question,
                "verified": verified,
                "evidence_count": len(evidence) if isinstance(evidence, list) else 0,
                "relevance_score": relevance_score,
                "matched_keywords": matched_keywords,
                "issues": issues
            })

        return {
            "total_checked": len(verified_results),
            "total_verified": sum(
                item["verified"] for item in verified_results
            ),
            "total_failed": sum(
                not item["verified"] for item in verified_results
            ),
            "results": verified_results,
            "status": "completed"
        }