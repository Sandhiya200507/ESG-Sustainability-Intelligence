# ESG Sustainability Intelligence

An AI-powered multi-agent platform for analysing Environmental, Social, and Governance (ESG) information from company sustainability reports and research sources.

## Project Overview

ESG Sustainability Intelligence helps users analyse company ESG information through automated document processing, research, evidence retrieval, verification, compliance checks, and report generation.

## Key Features

- ESG sustainability dashboard
- Company-wise ESG analysis
- PDF document extraction
- ESG category mapping
- Research using web search
- Questionnaire answer generation
- Evidence retrieval using RAG
- Evidence verification
- ESG compliance completeness checks
- PDF and JSON report generation
- Human approval and rejection workflow
- SQLite-based audit history
- Multi-agent execution monitoring

## Technology Stack

- Python
- Streamlit
- Pandas
- Matplotlib
- Plotly
- SQLite
- PyPDF
- ReportLab
- Tavily Search

## Multi-Agent Architecture

The platform uses specialised agents coordinated by an orchestrator.

Main agents include:

1. Planner Agent
2. Research Agent
3. Web Search Agent
4. Web Scraping Agent
5. Document Extraction Agent
6. ESG Mapping Agent
7. RAG Agent
8. Calculation Agent
9. Compliance Agent
10. Verification Agent
11. Report Generation Agent
12. Questionnaire Agent
13. Orchestrator Agent

See [ARCHITECTURE.md](ARCHITECTURE.md) for the system architecture diagram.

## Project Structure

```text
ESG_Sustainability_Intelligence/
│
├── agents/
├── dataset/
├── reports/
├── app.py
├── agent_registry.py
├── register_agents.py
├── audit_db.py
├── test_agents.py
├── requirements.txt
├── ARCHITECTURE.md
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Sandhiya200507/ESG-Sustainability-Intelligence.git
```

Move into the project folder:

```bash
cd ESG-Sustainability-Intelligence
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file and add your Tavily API key:

```text
TAVILY_API_KEY=your_api_key_here
```

Do not upload your actual API key to GitHub.

## Run the Application

```bash
python -m streamlit run app.py
```

## Testing

Run the agent registration test:

```bash
python test_agents.py
```

## Important Limitations

- ESG category detection uses keyword matching.
- Evidence relevance checks use keyword overlap.
- RAG retrieval is based on keyword matching rather than semantic vector search.
- Verification checks evidence presence and relevance, not factual truth.
- Compliance checks do not certify regulatory compliance.
- ESG coverage percentages are detection indicators, not actual ESG performance scores.

Human review is recommended before using generated reports for decisions.

## Deployment

The application is deployed using Streamlit Community Cloud.

## Author

B.Tech Artificial Intelligence and Data Science Project

## 🎥 Project Demo

[Watch ESG Sustainability Intelligence Demo](https://drive.google.com/file/d/1zMY4I8ZBRpcH78QsBZZ0Y0Ip6BxSmNNf/view?usp=sharing)





