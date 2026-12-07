# ESG Sustainability Intelligence – System Architecture

```mermaid
flowchart TD
    A["User"] --> B["Streamlit Dashboard"]

    B --> C["Agent Registry"]
    B --> D["Orchestrator"]

    D --> E["PDF Analysis Workflow"]
    D --> F["Company ESG Research Workflow"]

    E --> G["Document Extraction Agent"]
    G --> H["ESG Mapping Agent"]
    H --> I["RAG Agent"]

    F --> J["Research Agent"]
    J --> K["Web Search Agent"]
    K --> L["Questionnaire Agent"]
    L --> I

    I --> M["Verification Agent"]
    M --> N["Compliance Agent"]
    N --> O["Report Generation Agent"]

    O --> P["PDF Report"]
    O --> Q["JSON Report"]

    B --> R["ESG Excel Dataset"]
    B --> S["Dashboard and Charts"]

    D --> T["Execution Logs"]
    B --> U["Human Approval"]
    U --> V["SQLite Audit Database"]
```