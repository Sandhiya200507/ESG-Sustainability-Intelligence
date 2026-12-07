from agent_registry import AgentRegistry

from agents.orchestrator import OrchestratorAgent
from agents.planner import PlannerAgent
from agents.research import ResearchAgent
from agents.web_search import WebSearchAgent
from agents.web_scraping import WebScrapingAgent
from agents.document_extraction import DocumentExtractionAgent
from agents.esg_mapping import ESGMappingAgent
from agents.rag import RAGAgent
from agents.calculation import CalculationAgent
from agents.compliance import ComplianceAgent
from agents.verification import VerificationAgent
from agents.report_generation import ReportGenerationAgent
from agents.questionnaire import QuestionnaireAgent


def create_agent_registry():

    registry = AgentRegistry()

    registry.register_agent(
        "planner",
        PlannerAgent(),
        input_schema={"request": "string"},
        output_schema={"execution_plan": "list"}
    )

    registry.register_agent(
        "research",
        ResearchAgent(),
        input_schema={"company_name": "string"},
        output_schema={"research_status": "string"}
    )

    registry.register_agent(
        "web_search",
        WebSearchAgent(),
        input_schema={"query": "string"},
        output_schema={"results": "list"},
        tools=["web_search_provider"]
    )

    registry.register_agent(
        "web_scraping",
        WebScrapingAgent(),
        input_schema={"url": "string"},
        output_schema={"content": "string"},
        tools=["requests", "BeautifulSoup"]
    )

    registry.register_agent(
        "document_extraction",
        DocumentExtractionAgent(),
        input_schema={},
        output_schema={"pages": "list"},
        tools=["pypdf"]
    )

    registry.register_agent(
        "esg_mapping",
        ESGMappingAgent(),
        input_schema={"text": "string"},
        output_schema={"esg_mapping": "dict"}
    )

    registry.register_agent(
        "rag",
        RAGAgent(),
        input_schema={"query": "string"},
        output_schema={"evidence": "list"},
        tools=["document_retrieval"]
    )

    registry.register_agent(
        "calculation",
        CalculationAgent(),
        input_schema={"scores": "dict"},
        output_schema={"overall_esg_score": "number"}
    )

    registry.register_agent(
        "compliance",
        ComplianceAgent(),
        input_schema={"answers": "list"},
        output_schema={"results": "list"}
    )

    registry.register_agent(
        "verification",
        VerificationAgent(),
        input_schema={"answers": "list"},
        output_schema={"results": "list"}
    )

    registry.register_agent(
        "report_generation",
        ReportGenerationAgent(),
        input_schema={"company_name": "string"},
        output_schema={"report": "dict"}
    )

    registry.register_agent(
        "questionnaire",
        QuestionnaireAgent(),
        input_schema={
            "company_name": "string",
            "research_results": "list"
        },
        output_schema={"questionnaire": "list"}
    )

    orchestrator = OrchestratorAgent(registry)

    registry.register_agent(
        "orchestrator",
        orchestrator,
        input_schema={"agent_name": "string", "input_data": "dict"},
        output_schema={"execution_result": "dict"}
    )

    return registry, orchestrator


if __name__ == "__main__":
    registry, orchestrator = create_agent_registry()

    print("ESG Agent Registry Created Successfully!")
    print("Total Registered Agents:", len(registry.list_agents()))

    for agent_name in registry.list_agents():
        print("-", agent_name)