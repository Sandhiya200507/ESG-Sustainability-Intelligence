class PlannerAgent:

    def __init__(self):
        self.tasks = []

    def create_plan(self, request):

        self.tasks = [
            {
                "task": "Research ESG information",
                "agent": "research"
            },
            {
                "task": "Search for ESG documents",
                "agent": "web_search"
            },
            {
                "task": "Extract document information",
                "agent": "document_extraction"
            },
            {
                "task": "Map ESG information",
                "agent": "esg_mapping"
            },
            {
                "task": "Retrieve supporting evidence",
                "agent": "rag"
            },
            {
                "task": "Calculate ESG scores",
                "agent": "calculation"
            },
            {
                "task": "Validate ESG information",
                "agent": "compliance"
            },
            {
                "task": "Verify results",
                "agent": "verification"
            },
            {
                "task": "Generate ESG report",
                "agent": "report_generation"
            }
        ]

        return {
            "request": request,
            "total_tasks": len(self.tasks),
            "execution_plan": self.tasks
        }