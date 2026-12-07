import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


class WebScrapingAgent:

    def run(self, input_data):

        url = input_data.get("url")

        if not url:
            raise ValueError("Website URL is required")

        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
            raise ValueError("A valid HTTP or HTTPS URL is required")

        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "ESGResearchBot/1.0"}
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for element in soup(["script", "style", "nav", "footer"]):
            element.decompose()

        title = soup.title.get_text(strip=True) if soup.title else ""

        page_text = soup.get_text(separator=" ", strip=True)

        return {
            "url": url,
            "title": title,
            "content": page_text,
            "status": "completed"
        }