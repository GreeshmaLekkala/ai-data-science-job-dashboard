
import pandas as pd

df = pd.read_csv("data/jobs.csv")

# Remove repeated descriptions within each job category
unique_jobs = df.drop_duplicates(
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
    skills_df["required_skills"]
    .replace(skill_aliases)
)

# Count unique descriptions mentioning each skill
skill_counts = (
    skills_df.groupby(["job_role", "required_skills"])
    .size()
    .reset_index(name="description_count")
)

print("\nTOP 3 SKILLS BY JOB CATEGORY")

for role in unique_jobs["job_role"].unique():
    print(f"\n{role}")

    top_three = (
        skill_counts[skill_counts["job_role"] == role]
        .sort_values("description_count", ascending=False)
        .head(3)
    )

    print(
        top_three[
            ["required_skills", "description_count"]
        ].to_string(index=False)
    )
