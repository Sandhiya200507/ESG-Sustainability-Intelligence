class QuestionnaireAgent:

    def run(self, input_data):

        company_name = input_data.get("company_name")
        research_results = input_data.get("research_results", [])

        if not company_name:
            raise ValueError("Company name is required")

        questionnaire = []

        for topic_result in research_results:
            topic = topic_result.get("topic", "Unknown Topic")
            sources = topic_result.get("sources", [])

            evidence = []

            for source in sources:
                evidence.append({
                    "title": source.get("title", "Untitled"),
                    "url": source.get("url", ""),
                    "content": source.get("content", "")
                })

            questionnaire.append({
                "topic": topic,
                "answer": (
                    evidence[0]["content"]
                    if evidence and evidence[0]["content"]
                    else "Insufficient evidence available"
                ),
                "evidence": evidence,
                "status": (
                    "Draft answer generated"
                    if evidence and evidence[0]["content"]
                    else "Needs manual review"
                )
            })

        return {
            "company_name": company_name,
            "questionnaire": questionnaire
        }