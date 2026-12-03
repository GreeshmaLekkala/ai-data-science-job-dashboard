import pandas as pd

df = pd.read_csv("data/jobs.csv")

print("TOTAL RECORDS:", len(df))
print("UNIQUE JOB IDs:", df["job_id"].nunique())
print("UNIQUE COMPANIES:", df["company"].nunique())

print("\nDATA QUALITY BY ROLE")

for role, group in df.groupby("job_role"):
    print("\nRole:", role)
    print("Total postings:", len(group))
    print("Unique descriptions:", group["description"].nunique())
    print("Unique companies:", group["company"].nunique())

print("\nTOP COMPANIES")
print(df["company"].value_counts().head(10))