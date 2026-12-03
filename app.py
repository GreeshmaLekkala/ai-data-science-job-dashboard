
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI & Data Science Job Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("data/jobs.csv")

df = load_data()

# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("📊 AI & Data Science Job Dashboard")

st.caption(
    "Explore collected AI and Data Science job postings "
    "and frequently detected technical skills."
)

st.info(
    "Data source: Adzuna API. Counts represent collected job records, "
    "not a verified count of all currently active vacancies."
)

# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Dashboard Filters")

roles = st.sidebar.multiselect(
    "Select Job Category",
    options=sorted(df["job_role"].dropna().unique()),
    default=sorted(df["job_role"].dropna().unique())
)

companies = st.sidebar.multiselect(
    "Select Company",
    options=sorted(df["company"].dropna().unique()),
    default=sorted(df["company"].dropna().unique())
)

locations = st.sidebar.multiselect(
    "Select Location",
    options=sorted(df["location"].dropna().unique()),
    default=sorted(df["location"].dropna().unique())
)

# Apply filters
filtered_df = df[
    (df["job_role"].isin(roles)) &
    (df["company"].isin(companies)) &
    (df["location"].isin(locations))
].copy()

# ==========================================
# 5. DASHBOARD OVERVIEW
# ==========================================

st.subheader("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Job Records", len(filtered_df))

col2.metric(
    "AI Engineer",
    len(filtered_df[
        filtered_df["job_role"] == "AI Engineer"
    ])
)

col3.metric(
    "Data Scientist",
    len(filtered_df[
        filtered_df["job_role"] == "Data Scientist"
    ])
)

col4.metric(
    "Machine Learning Engineer",
    len(filtered_df[
        filtered_df["job_role"] == "Machine Learning Engineer"
    ])
)

st.divider()

# ==========================================
# 6. JOB OPPORTUNITIES BY CATEGORY
# ==========================================

st.subheader("1. Job Opportunities by Category")

job_counts = (
    filtered_df.groupby("job_role")
    .size()
    .reset_index(name="Job Count")
)

if not job_counts.empty:

    fig = px.bar(
        job_counts,
        x="job_role",
        y="Job Count",
        color="job_role",
        text="Job Count",
        title="Collected Job Records by Category",
        labels={
            "job_role": "Job Category",
            "Job Count": "Number of Records"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No job records match the selected filters.")

# ==========================================
# 7. TOP 15 JOB LOCATIONS
# ==========================================

st.subheader("2. Top 15 Locations by Job Records")

location_counts = (
    filtered_df.groupby("location")
    .size()
    .reset_index(name="Job Count")
    .sort_values("Job Count", ascending=False)
    .head(15)
)

if not location_counts.empty:

    fig_location = px.bar(
        location_counts,
        x="Job Count",
        y="location",
        orientation="h",
        text="Job Count",
        title="Top 15 Locations",
        labels={
            "location": "Location",
            "Job Count": "Number of Records"
        }
    )

    fig_location.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_location, use_container_width=True)

else:
    st.info("No location data available.")

# ==========================================
# 8. TOP THREE DETECTED SKILLS
# ==========================================

st.subheader("3. Top Three Detected Skills by Job Category")

# Remove repeated descriptions within each role
unique_jobs = filtered_df.drop_duplicates(
    subset=["job_role", "description"]
).copy()

# Standardize equivalent skill names
skill_aliases = {
    "LLM": "Large Language Models",
    "Large Language Models": "Large Language Models",
    "NLP": "Natural Language Processing",
    "Natural Language Processing": "Natural Language Processing"
}

# Split skills into individual values
unique_jobs["required_skills"] = (
    unique_jobs["required_skills"]
    .fillna("")
    .str.split(",")
)

skills_df = unique_jobs.explode("required_skills")

skills_df["required_skills"] = (
    skills_df["required_skills"].str.strip()
)

skills_df = skills_df[
    skills_df["required_skills"] != ""
].copy()

# Standardize skill names
skills_df["required_skills"] = (
    skills_df["required_skills"].replace(skill_aliases)
)

# Count descriptions mentioning each skill
skill_counts = (
    skills_df.groupby(["job_role", "required_skills"])
    .size()
    .reset_index(name="Description Count")
)

# Select top three skills per role
top_skills = (
    skill_counts.sort_values(
        ["job_role", "Description Count", "required_skills"],
        ascending=[True, False, True]
    )
    .groupby("job_role")
    .head(3)
)

if not top_skills.empty:

    fig_skills = px.bar(
        top_skills,
        x="Description Count",
        y="required_skills",
        color="job_role",
        facet_col="job_role",
        orientation="h",
        title="Top Detected Skills in Unique Job Descriptions",
        labels={
            "required_skills": "Detected Skill",
            "Description Count": "Unique Descriptions",
            "job_role": "Job Category"
        }
    )

    fig_skills.update_layout(showlegend=False)

    st.plotly_chart(fig_skills, use_container_width=True)

else:
    st.info("No detected skills found for these filters.")

st.caption(
    "Skill counts represent unique job descriptions mentioning each "
    "skill. They are keyword-detected and are not verified employer "
    "requirement counts."
)

# ==========================================
# 9. TOP 10 COMPANIES
# ==========================================

st.subheader("4. Top 10 Companies in Collected Data")

company_counts = (
    filtered_df.groupby("company")
    .size()
    .reset_index(name="Job Count")
    .sort_values("Job Count", ascending=False)
    .head(10)
)

if not company_counts.empty:

    fig_company = px.bar(
        company_counts,
        x="Job Count",
        y="company",
        orientation="h",
        text="Job Count",
        title="Top 10 Companies by Collected Job Records",
        labels={
            "company": "Company",
            "Job Count": "Number of Records"
        }
    )

    fig_company.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_company, use_container_width=True)

else:
    st.info("No company data available.")

# ==========================================
# 10. JOB POSTING DETAILS
# ==========================================

st.subheader("5. Job Posting Details")

display_columns = [
    "job_title",
    "job_role",
    "company",
    "location",
    "required_skills",
    "salary_min",
    "salary_max",
    "job_url"
]

available_columns = [
    column for column in display_columns
    if column in filtered_df.columns
]

st.dataframe(
    filtered_df[available_columns],
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 11. PROJECT FOOTER
# ==========================================

st.caption(
    "Project: Group 3 | AI and Data Science Job Dashboard | "
    "Data source: Adzuna API"
)
