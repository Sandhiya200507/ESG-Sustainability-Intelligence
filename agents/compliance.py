class ComplianceAgent:

    def __init__(self):
        self.esg_keywords = {
            "Environmental": [
                "carbon", "emissions", "climate", "energy",
                "water", "waste", "pollution", "renewable",
                "sustainability", "environment"
            ],
            "Social": [
                "employee", "workers", "diversity", "health",
                "safety", "human rights", "community",
                "training", "equality", "social"
            ],
            "Governance": [
                "governance", "ethics", "board", "audit",
                "transparency", "corruption", "risk",
                "policy", "compliance", "accountability"
            ]
        }

    def run(self, input_data):

        answers = input_data.get("answers", [])

        if not isinstance(answers, list):
            raise ValueError("Answers must be provided as a list")

        results = []
        category_coverage = {
            "Environmental": 0,
            "Social": 0,
            "Governance": 0
        }

        for answer in answers:

            if not isinstance(answer, dict):
                raise ValueError("Each answer must be a dictionary")

            question = answer.get("question", "")
            response = answer.get("answer", "")
            evidence = answer.get("evidence", [])

            issues = []
            evidence_texts = []
            evidence_sources = []

            if not isinstance(question, str) or not question.strip():
                issues.append("Missing question")

            if not isinstance(response, str) or not response.strip():
                issues.append("Missing answer")

            if not isinstance(evidence, list) or not evidence:
                issues.append("Supporting evidence is missing")

            else:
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

                    evidence_texts.append(evidence_text)
                    evidence_sources.append(evidence_source)

            combined_text = (
                str(question) + " " +
                str(response) + " " +
                " ".join(evidence_texts)
            ).lower()

            detected_categories = []

            for category, keywords in self.esg_keywords.items():

                matched_keywords = [
                    keyword for keyword in keywords
                    if keyword in combined_text
                ]

                if matched_keywords:
                    detected_categories.append(category)
                    category_coverage[category] += 1

            results.append({
                "question": question,
                "compliant": len(issues) == 0,
                "issues": issues,
                "evidence_count": len(evidence_texts),
                "source_count": len(set(evidence_sources)),
                "detected_esg_categories": detected_categories,
                "review_status": (
                    "Ready for Review"
                    if len(issues) == 0
                    else "Needs Attention"
                )
            })

        total_answers = len(results)

        category_coverage_percentage = {
            category: round((count / total_answers) * 100, 2)
            if total_answers > 0 else 0
            for category, count in category_coverage.items()
        }

        passed = sum(r["compliant"] for r in results)
        failed = sum(not r["compliant"] for r in results)

        return {
            "total_checked": len(results),
            "passed": passed,
            "failed": failed,
            "results": results,
            "category_coverage": category_coverage,
            "category_coverage_percentage": category_coverage_percentage,
            "status": "completed"
        }