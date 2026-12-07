from agents.web_search import WebSearchAgent


class ResearchAgent:

    def __init__(self):
        self.web_search = WebSearchAgent()

    def run(self, input_data):

        company_name = input_data.get("company_name")

        if not company_name:
            raise ValueError("Company name is required")

        topics = [
            "Environmental performance",
            "Social responsibility",
            "Corporate governance"
        ]

        research_results = []

        for topic in topics:

            query = f"{company_name} {topic} ESG report"

            search_output = self.web_search.run({
                "query": query
            })

            research_results.append({
                "topic": topic,
                "query": query,
                "sources": search_output["results"]
            })

        return {
            "company_name": company_name,
            "research_status": "completed",
            "topics": topics,
            "research_results": research_results,
            "source_status": "Search results retrieved; sources require review"
        }