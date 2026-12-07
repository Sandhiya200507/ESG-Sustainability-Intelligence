import streamlit as st
import pandas as pd
import plotly.express as px
from audit_db import initialize_audit_db, save_audit_record, get_audit_records
initialize_audit_db()
st.set_page_config(
    page_title="ESG Sustainability Intelligence",
    page_icon="🌱",
    layout="wide"
)

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #F0F7F1, #FFFFFF);
}

/* Main Content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main Title */
h1 {
    color: #14532D !important;
    font-size: 38px !important;
    font-weight: 800 !important;
}

/* Section Headings */
h2, h3 {
    color: #166534 !important;
    font-weight: 700 !important;
}

/* Paragraph Text */
p, label {
    color: #334155;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #BBDFC3;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(20, 83, 45, 0.08);
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #15803D;
    font-size: 30px;
    font-weight: 800;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E5F2E8;
    border-right: 1px solid #C6DEC9;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #C6DEC9;
    border-radius: 12px;
    overflow: hidden;
}

/* Buttons */
.stButton button {
    background-color: #15803D;
    color: white;
    border-radius: 8px;
    border: none;
}

/* Input Fields */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 8px;
}

/* Success Message */
.stAlert {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

st.title("🌱 ESG Sustainability Intelligence")
st.write("Monitor Environmental, Social and Governance performance.")

# 1. Load ESG Excel Dataset
df = pd.read_excel("dataset/esg_data.xlsx")

# Convert actual ESG score columns to numeric
score_columns = [
    "environment_score",
    "social_score",
    "governance_score"
]

for col in score_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Calculate average ESG score using dataset scores
df["ESG Score"] = df[score_columns].mean(axis=1)

# 10. Data Validation

st.subheader("🔍 Data Validation Report")

# Dataset Information
st.write("Total Rows:", df.shape[0])
st.write("Total Columns:", df.shape[1])

# Missing Values
st.write("Missing Values Report")

missing_values = df.isnull().sum()

st.dataframe(
    missing_values.reset_index()
    .rename(columns={
        "index": "Column",
        0: "Missing Values"
    }),
    use_container_width=True
)

# Duplicate Records
duplicate_count = df.duplicated().sum()

st.metric("Duplicate Records", duplicate_count)

# ESG Score Summary
st.write("ESG Score Summary")

st.dataframe(df[score_columns].describe())

# 2. Industry Filter
st.sidebar.header("Dashboard Filters")

industry_list = ["All Industries"] + sorted(
    df["industry"].dropna().unique().tolist()
)

selected_industry = st.sidebar.selectbox(
    "Select Industry",
    industry_list
)

if selected_industry != "All Industries":
    filtered_df = df[df["industry"] == selected_industry].copy()
else:
    filtered_df = df.copy()

# 3. ESG Performance Overview
st.subheader("📊 ESG Performance Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average ESG Score",
        round(filtered_df["ESG Score"].mean(), 2)
    )

with col2:
    st.metric(
        "Top ESG Score",
        round(filtered_df["ESG Score"].max(), 2)
    )

with col3:
    st.metric(
        "Companies Analysed",
        len(filtered_df)
    )

# 4. Dataset Preview
st.subheader("📋 ESG Dataset Preview")
st.dataframe(filtered_df.head(10), use_container_width=True)

# 5. Top 10 Companies ESG Chart
st.subheader("📈 Top 10 Companies by ESG Score")

top_companies = filtered_df.nlargest(10, "ESG Score")

fig = px.bar(
    top_companies,
    x="name",
    y="ESG Score",
    color="ESG Score",
    title="Company ESG Performance"
)

st.plotly_chart(fig, use_container_width=True)

# 6. ESG Grade Distribution
st.subheader("🌍 ESG Grade Distribution")

grade_data = filtered_df[
    ["environment_grade", "social_grade", "governance_grade"]
].melt(
    var_name="ESG Category",
    value_name="Grade"
)

fig2 = px.histogram(
    grade_data,
    x="Grade",
    color="ESG Category",
    barmode="group",
    title="Distribution of ESG Grades"
)

st.plotly_chart(fig2, use_container_width=True)

# 7. ESG Category Analysis
st.subheader("🌱 ESG Category Analysis")

category_data = pd.DataFrame({
    "Category": ["Environmental", "Social", "Governance"],
    "Score": [
        filtered_df["environment_score"].mean(),
        filtered_df["social_score"].mean(),
        filtered_df["governance_score"].mean()
    ]
})

fig3 = px.pie(
    category_data,
    names="Category",
    values="Score",
    title="ESG Category Score Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# 8. Company-wise ESG Analysis
st.subheader("🏢 Company-wise ESG Analysis")

search_company = st.text_input("🔍 Search Company Name")

if search_company:
    search_results = filtered_df[
        filtered_df["name"].str.contains(
            search_company, case=False, na=False
        )
    ]
else:
    search_results = filtered_df

company_list = search_results["name"].dropna().unique().tolist()
if company_list:
    selected_company = st.selectbox(
        "Select a Company",
        company_list
    )

    company_data = filtered_df[
        filtered_df["name"] == selected_company
    ].iloc[0]

    st.write("Company Name:", company_data["name"])
    st.write("Industry:", company_data["industry"])
    st.write("Environmental Grade:", company_data["environment_grade"])
    st.write("Social Grade:", company_data["social_grade"])
    st.write("Governance Grade:", company_data["governance_grade"])

    st.metric(
        "Calculated ESG Score",
        round(company_data["ESG Score"], 2)
    )
else:
    st.warning("No companies found for this industry.")

st.success("ESG Dashboard Created Successfully!")




# ==============================
# MULTI-AGENT MONITORING DASHBOARD
# ==============================

from register_agents import create_agent_registry

registry, orchestrator = create_agent_registry()

if st.button("Test Agent Execution"):

    try:
        result = orchestrator.run_agent(
            "calculation",
            {
                "scores": {
                    "environmental": 85,
                    "social": 75,
                    "governance": 90
                }
            }
        )

        st.success("Calculation Agent executed successfully!")
        st.write(result)

    except Exception as e:
        st.error(f"Agent Error: {"environmental"}")
if st.button("Test Multi-Agent Workflow"):

    workflow_steps = [
        {
            "agent_name": "calculation",
            "input_data": {
                "scores": {
                    "environmental": 85,
                    "social": 75,
                    "governance": 90
                }
            }
        },
        {
            "agent_name": "compliance",
            "input_data": {
                "answers": [
                    {
                        "question": "Does the company disclose ESG information?",
                        "answer": "Yes",
                        "evidence": "ESG report"
                    }
                ]
            }
        }
    ]

    if st.button("Test Multi-Agent Workflow", key="multi_agent_workflow_1"):

      workflow_steps = [
        {
            "agent_name": "calculation",
            "input_data": {
                "scores": {
                    "environmental": 85,
                    "social": 75,
                    "governance": 90
                }
            }
        },
        {
            "agent_name": "compliance",
            "input_data": {
                "answers": [
                    {
                        "question": "Does the company disclose ESG information?",
                        "answer": "Yes",
                        "evidence": "ESG report"
                    }
                ]
            }
        }
    ]
if st.button("Test Multi-Agent Workflow", key="multi_agent_workflow"):
    result = orchestrator.run_workflow(workflow_steps)

    st.subheader("Multi-Agent Workflow Results")
    st.json(result)

if st.button("Test Agent Failure Recovery", key="failure_recovery"):
    result = orchestrator.run_workflow([
        {
            "agent_name": "invalid_agent",
            "input_data": {}
        }
    ])

    st.subheader("Failure Recovery Results")
    st.json(result)

st.header("Company ESG Research")

company_name = st.text_input(
    "Enter Company Name",
    key="company_esg_research"
)

if st.button("Start ESG Research", key="start_esg_research"):

    if company_name.strip():

        try:
            company = company_name.strip()

            # 1. ESG Research
            result = orchestrator.run_agent(
                "research",
                {"company_name": company}
            )

            st.success("ESG Research Completed!")

            # 2. Questionnaire Auto-Fill
            questionnaire_result = orchestrator.run_agent(
                "questionnaire",
                {
                    "company_name": company,
                    "research_results": result["research_results"]
                }
            )

            questionnaire = questionnaire_result["questionnaire"]

            st.subheader("ESG Questionnaire Auto-Fill")

            verification_answers = []
            compliance_answers = []
            all_retrieved_evidence = []

            # 3. RAG Evidence Retrieval
            for item in questionnaire:

                topic = item["topic"]
                answer = item["answer"]
                evidence = item["evidence"]

                st.write("Topic:", topic)
                st.write("Answer:", answer)
                st.write("Status:", item["status"])

                # Prepare evidence for verification and compliance
                formatted_evidence = []

                documents = []

                for source_item in evidence:

                    content = source_item.get("content", "")
                    url = source_item.get("url", "")

                    formatted_evidence.append({
                        "text": content,
                        "source": url
                    })

                    if content.strip():
                        documents.append({
                            "text": content,
                            "source": url
                        })

                verification_answers.append({
                    "question": topic,
                    "answer": answer,
                    "evidence": formatted_evidence
                })

                compliance_answers.append({
                    "question": topic,
                    "answer": answer,
                    "evidence": formatted_evidence
                })

                # Retrieve relevant evidence
                rag_evidence = []

                if documents:
                    rag_result = orchestrator.run_agent(
                        "rag",
                        {
                            "query": topic,
                            "documents": documents,
                            "source": "ESG Research Sources"
                        }
                    )

                    rag_evidence = rag_result["evidence"]
                    all_retrieved_evidence.extend(rag_evidence)

                with st.expander("View Supporting Evidence"):
                    for source_item in evidence:

                        st.write("Title:", source_item["title"])
                        st.write("Content:", source_item["content"])

                        if source_item["url"]:
                            st.markdown(
                                f"[Read Source]({source_item['url']})"
                            )

                with st.expander("View RAG Retrieved Evidence"):
                    if rag_evidence:
                        for retrieved in rag_evidence:
                            st.write("Source:", retrieved["source"])
                            st.write("Content:", retrieved["text"])
                            st.write("Relevance Score:", retrieved["score"])
                    else:
                        st.info("No matching evidence retrieved.")

                st.divider()

            # 4. Evidence Verification
            verification_result = orchestrator.run_agent(
                "verification",
                {"answers": verification_answers}
            )

            st.subheader("Evidence Verification Results")

            st.metric(
                "Verified Answers",
                verification_result["total_verified"]
            )

            st.metric(
                "Failed Answers",
                verification_result["total_failed"]
            )

            st.dataframe(
                verification_result["results"],
                use_container_width=True
            )

            # 5. Compliance Checking
            compliance_result = orchestrator.run_agent(
                "compliance",
                {"answers": compliance_answers}
            )

            st.subheader("ESG Compliance Results")

            st.metric(
                "Compliance Passed",
                compliance_result["passed"]
            )

            st.metric(
                "Compliance Failed",
                compliance_result["failed"]
            )

            st.dataframe(
                compliance_result["results"],
                use_container_width=True
            )

            # 6. ESG Report Generation
            report_result = orchestrator.run_agent(
                "report_generation",
                {
                    "company_name": company,
                    "esg_results": {
                        "Research Topics": [
                            item["topic"] for item in questionnaire
                        ]
                    },
                    "evidence": all_retrieved_evidence,
                    "compliance": compliance_result,
                    "verification": verification_result
                }
            )

            st.subheader("ESG Report Generation")

            if report_result["status"] == "completed":

                st.success("ESG Report Generated Successfully!")

                st.write("PDF Report:", report_result["pdf_file"])
                st.write("JSON Report:", report_result["json_file"])

                pdf_path = report_result["pdf_file"]
                json_path = report_result["json_file"]

                with open(pdf_path, "rb") as pdf_file:
                    st.download_button(
                        "Download ESG PDF Report",
                        data=pdf_file,
                        file_name="ESG_Report.pdf",
                        mime="application/pdf"
                    )

                with open(json_path, "rb") as json_file:
                    st.download_button(
                        "Download ESG JSON Report",
                        data=json_file,
                        file_name="ESG_Report.json",
                        mime="application/json"
                    )

        except Exception as e:
            st.error(f"ESG Workflow Error: {e}")

    else:
        st.warning("Please enter a company name.")

           

st.header("Multi-Agent Monitoring Dashboard")

agent_details = registry.list_agents()


st.subheader("Agent Status Overview")

status_rows = []

for agent_name, details in agent_details.items():
    status_rows.append({
        "Agent Name": agent_name,
        "Status": details["status"],
        "Tools": ", ".join(details["tools"]) if details["tools"] else "None",
        "Error": details["error"] or "No errors"
    })

status_df = pd.DataFrame(status_rows)

st.dataframe(status_df, use_container_width=True)

st.subheader("Agent Execution Details")

for agent_name, details in agent_details.items():
    with st.expander(agent_name):
        st.write("Status:", details["status"])
        st.write("Input Schema:", details["input_schema"])
        st.write("Output Schema:", details["output_schema"])
        st.write("Tools:", details["tools"])
        st.write("Execution Logs:", details["logs"])
st.divider()
st.subheader("Agent Performance Monitoring")

performance_rows = []

for agent_name, details in registry.list_agents().items():

    logs = details["logs"]

    total = len(logs)
    completed = sum(
        log["status"] == "completed" for log in logs
    )
    failed = sum(
        log["status"] == "failed" for log in logs
    )

    success_rate = (
        round((completed / total) * 100, 2)
        if total else 0
    )

    performance_rows.append({
        "Agent Name": agent_name,
        "Total Executions": total,
        "Completed": completed,
        "Failed": failed,
        "Success Rate (%)": success_rate
    })

performance_df = pd.DataFrame(performance_rows)

st.dataframe(performance_df, use_container_width=True)

# ==============================
# PLANNER AGENT EXECUTION
# ==============================

st.divider()
st.header("Run ESG Agent")

st.subheader("Planner Agent")

user_request = st.text_area(
    "Enter your ESG analysis request",
    placeholder="Example: Analyse the ESG performance of a company"
)

if st.button("Generate Execution Plan"):
    if user_request.strip():
        planner_agent = registry.get_agent("planner")
        plan = planner_agent.create_plan(user_request)

        st.success("Execution plan generated successfully!")
        st.json(plan)
    else:
        st.warning("Please enter an ESG analysis request.")



# ==============================
# RESEARCH AGENT EXECUTION
# ==============================

st.divider()
st.header("ESG Company Research")

company_name = st.text_input(
    "Enter Company Name",
    placeholder="Example: Tata Consultancy Services"
)

if st.button("Start ESG Research"):
    if company_name.strip():
        research_agent = registry.get_agent("research")

        result = research_agent.run({
            "company_name": company_name
        })

        st.success("Research request processed!")
        for topic_result in result["research_results"]:
         st.subheader(topic_result["topic"])

    for source in topic_result["sources"]:
        with st.expander(source.get("title", "View Source")):
            st.write(source.get("content", "No description available"))

            if source.get("url"):
                st.markdown(f"[Read Full Source]({source['url']})")
    else:
        st.warning("Please enter a company name.")



        # ==============================
# WEB SEARCH AGENT
# ==============================

st.divider()
st.header("ESG Web Search")

search_query = st.text_input(
    "Enter ESG Search Query",
    placeholder="Example: TCS sustainability report 2025"
)

if st.button("Search ESG Information"):
    if search_query.strip():
        web_agent = registry.get_agent("web_search")

        try:
            result = web_agent.run({
                "query": search_query
            })

            st.success("Search completed successfully!")

            for item in result.get("results", []):
                st.subheader(item.get("title", "Search Result"))
                st.write(item.get("content", "No content available"))
                st.write("Source:", item.get("url", ""))
                st.write("Relevance Score:", item.get("score", 0))
                st.divider()

        except Exception as e:
            st.error(f"Web Search Error: {e}")

    else:
        st.warning("Please enter a search query.")



        # ==============================
# WEB SCRAPING AGENT
# ==============================

st.divider()
st.header("ESG Website Content Extraction")

website_url = st.text_input(
    "Enter ESG Website URL",
    placeholder="https://example.com/sustainability"
)

if st.button("Extract Website Content"):
    if website_url.strip():
        scraper = registry.get_agent("web_scraping")

        try:
            result = scraper.run({
                "url": website_url
            })

            st.success("Website content extracted successfully!")
            st.subheader(result["title"])
            st.write(result["content"][:5000])
            st.write("Source:", result["url"])

        except Exception as e:
            st.error(f"Scraping Error: {e}")
    else:
        st.warning("Please enter a website URL.")



        st.divider()
st.divider()
st.header("ESG PDF Report Analysis")

uploaded_pdf = st.file_uploader(
    "Upload your ESG Sustainability Report",
    type=["pdf"]
)

rag_query = st.text_input(
    "Enter a question about your ESG report",
    placeholder="Example: What are the company's carbon emissions?"
)

if st.button("Run Complete ESG Analysis"):

    if uploaded_pdf is not None and rag_query.strip():

        try:
            with st.spinner("Running ESG multi-agent workflow..."):

                workflow_result = orchestrator.run_pdf_analysis(
                    uploaded_file=uploaded_pdf,
                    query=rag_query
                )

            st.session_state["extracted_pages"] = (
                workflow_result["extraction"]["pages"]
            )

            st.session_state["pdf_workflow_result"] = workflow_result

            st.success("ESG Multi-Agent Workflow Completed!")

        except Exception as e:
            st.error(f"ESG Workflow Error: {e}")

    elif uploaded_pdf is None:
        st.warning("Please upload a PDF report.")

    else:
        st.warning("Please enter a question about the ESG report.")


# Display workflow results
if "pdf_workflow_result" in st.session_state:

    workflow_result = st.session_state["pdf_workflow_result"]

    st.subheader("1. Document Extraction")

    extraction = workflow_result["extraction"]

    st.write("File Name:", extraction["file_name"])
    st.write("Total Pages:", extraction["total_pages"])

    for page in extraction["pages"]:
        with st.expander(f"Page {page['page_number']}"):
            st.write(page["text"])

    st.divider()

    st.subheader("2. ESG Category Mapping")

    mapping_result = workflow_result["esg_mapping"]

    for category, details in mapping_result["esg_mapping"].items():

        with st.expander(category.upper()):

            st.write(
                "Matched Keywords:",
                details["matched_keywords"]
            )

            st.write(
                "Total Matches:",
                details["total_matches"]
            )

            st.write("Evidence Sentences:")

            for sentence in details["evidence"]:
                st.write("- ", sentence)

    st.divider()

    st.subheader("3. RAG Evidence Retrieval")

    rag_result = workflow_result["evidence"]

    st.write("Evidence Found:", rag_result["evidence_count"])

    for item in rag_result["evidence"]:

        st.write("Source:", item["source"])
        st.write("Page:", item["page"])
        st.write("Relevance Score:", item["score"])
        st.write(item["text"])
        st.divider()

    if not rag_result["evidence"]:
        st.info("No matching evidence found.")

        st.divider()

# 4. Verification Results
    st.subheader("4. Verification Results")

    verification_result = workflow_result["verification"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Checked", verification_result["total_checked"])
    col2.metric("Verified", verification_result["total_verified"])
    col3.metric("Failed", verification_result["total_failed"])

    st.dataframe(
        verification_result["results"],
        use_container_width=True
    )

    st.divider()

    # 5. Compliance Results
    st.subheader("5. Compliance Results")

    compliance_result = workflow_result["compliance"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Checked", compliance_result["total_checked"])
    col2.metric("Passed", compliance_result["passed"])
    col3.metric("Failed", compliance_result["failed"])

    st.dataframe(
        compliance_result["results"],
        use_container_width=True
    )

# ESG Category Coverage
    st.subheader("ESG Category Coverage")

    category_coverage = compliance_result["category_coverage"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Environmental",
        category_coverage["Environmental"]
    )

    col2.metric(
        "Social",
        category_coverage["Social"]
    )

    col3.metric(
        "Governance",
        category_coverage["Governance"]
    )

    st.bar_chart(category_coverage)
    category_percentage = compliance_result["category_coverage_percentage"]

    st.subheader("ESG Category Coverage Percentage")

    col1, col2, col3 = st.columns(3)

    col1.metric("Environmental", f'{category_percentage["Environmental"]}%')
    col2.metric("Social", f'{category_percentage["Social"]}%')
    col3.metric("Governance", f'{category_percentage["Governance"]}%')
    st.info(
        "Note: ESG coverage percentages represent keyword-based "
        "category detection in the analysed answers. They do not "
        "represent actual ESG performance scores or regulatory compliance."
    )
    st.divider()
# 7. Human Approval & Audit History
    st.subheader("7. Human Approval & Audit History")

    if "esg_audit_history" not in st.session_state:
        st.session_state["esg_audit_history"] = []

    if "esg_approval_status" not in st.session_state:
        st.session_state["esg_approval_status"] = "Pending Review"

    st.write(
        "Current Approval Status:",
        st.session_state["esg_approval_status"]
    )

    approval_comment = st.text_area(
        "Enter Approval / Rejection Comments",
        key="esg_approval_comment"
    )

    col1, col2 = st.columns(2)

    with col1:
       if st.button("Approve ESG Report", key="approve_esg_report"):
        st.session_state["esg_approval_status"] = "Approved"

        save_audit_record(
            report_result["pdf_file"],
            "Approved",
            approval_comment
        )

        st.success("ESG Report Approved!")
    with col2:
       if st.button("Reject ESG Report", key="reject_esg_report"):
        st.session_state["esg_approval_status"] = "Rejected"

        save_audit_record(
            report_result["pdf_file"],
            "Rejected",
            approval_comment
        )

        st.warning("ESG Report Rejected!")
    st.subheader("Approval Audit History")

    audit_records = get_audit_records()

    if audit_records:
        st.dataframe(
            audit_records,
            use_container_width=True
        )
    else:
        st.info("No approval history available yet.")

    st.divider()
    # 6. ESG Report Generation
    st.subheader("6. ESG Report Generation")

    report_result = workflow_result["report"]

    st.success("ESG Report Generated Successfully!")

    st.write("Report Status:", report_result["status"])

    if report_result["status"] == "completed":

        with open(report_result["pdf_file"], "rb") as pdf_file:
            st.download_button(
                label="Download ESG PDF Report",
                data=pdf_file.read(),
                file_name="ESG_Report.pdf",
                mime="application/pdf"
            )

        with open(report_result["json_file"], "rb") as json_file:
            st.download_button(
                label="Download ESG JSON Report",
                data=json_file.read(),
                file_name="ESG_Report.json",
                mime="application/json"
            )

    st.divider()

st.header("Multi-Agent Execution Monitoring")

# Execution summary
summary = orchestrator.get_execution_summary()

col1, col2, col3 = st.columns(3)

col1.metric("Total Executions", summary["total_executions"])
col2.metric("Completed", summary["completed"])
col3.metric("Failed", summary["failed"])

st.metric("Success Rate", f'{summary["success_rate"]}%')

# Agent status
st.subheader("Agent Status")

agent_details = registry.list_agents()

for agent_name, details in agent_details.items():
    st.write(f"**{agent_name}**")
    st.write("Status:", details["status"])

    if details["error"]:
        st.error(details["error"])

    st.divider()

# Execution logs
st.subheader("Execution Logs")

logs = orchestrator.get_execution_logs()

if logs:
    st.dataframe(logs, use_container_width=True)
else:
    st.info("No agent executions recorded yet.")
    st.divider()
st.subheader("Agent Execution Timeline")

logs = orchestrator.get_execution_logs()

if logs:
    for index, log in enumerate(logs, start=1):
        st.write(f"Step {index}: {log['agent']}")
        st.write("Status:", log["status"])
        st.write(
            "Execution Time:",
            f"{log['execution_time_seconds']} seconds"
        )
        st.write("Started:", log["start_time"])
        st.divider()
else:
    st.info("No execution timeline available yet.")