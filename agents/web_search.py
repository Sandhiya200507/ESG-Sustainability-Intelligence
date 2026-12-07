import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

class WebSearchAgent:

    def __init__(self):
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            raise ValueError("TAVILY_API_KEY is missing from .env")

        self.client = TavilyClient(api_key=api_key)

    def run(self, input_data):
        query = input_data.get("query")

        if not query:
            raise ValueError("Search query is required")

        response = self.client.search(
            query=query,
            max_results=5
        )

        return {
            "query": query,
            "results": response.get("results", [])
        }