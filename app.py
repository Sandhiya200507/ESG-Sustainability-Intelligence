import streamlit as st
import pandas as pd
import plotly.express as px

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