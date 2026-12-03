
import os
import re
import re
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

if not APP_ID or not APP_KEY:
    raise ValueError("Adzuna credentials missing. Check your .env file.")

JOB_SEARCHES = {
    "AI Engineer": [
        "AI Engineer",
        "Applied AI Engineer"
    ],
    "Data Scientist": [
        "Data Scientist",
        "Senior Data Scientist",
        "Junior Data Scientist"
    ],
    "Machine Learning Engineer": [
        "Machine Learning Engineer",
        "ML Engineer"
    ]
}


SKILLS = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Natural Language Processing",
    "NLP",
    "Generative AI",
    "Large Language Models",
    "LLM",
    "LangChain",
    "Computer Vision",
    "Statistics",
    "Pandas",
    "NumPy",
    "Spark",
    "AWS",
    "Azure",
    "Google Cloud",
    "Docker",
    "Kubernetes",
    "MLOps",
    "Data Engineering",
    "Data Visualization",
    "Power BI",
    "Tableau",
    "R"
]


all_jobs = []

for role, search_terms in JOB_SEARCHES.items():

    for search_term in search_terms:

        print(f"Fetching: {search_term}")

        url = "https://api.adzuna.com/v1/api/jobs/us/search/1"

        params = {
            "app_id": APP_ID,
            "app_key": APP_KEY,
            "results_per_page": 20,
            "what": search_term,
            "content-type": "application/json"
        }

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        print("Matching results reported:", data.get("count", 0))

        for job in data.get("results", []):
            description = job.get("description", "")

            detected_skills = []

            for skill in SKILLS:
                pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

                if re.search(pattern, description, re.IGNORECASE):
                    detected_skills.append(skill)

            all_jobs.append({
                "job_title": job.get("title", ""),
                "job_role": role,
                "company": job.get("company", {}).get("display_name", ""),
                "location": job.get("location", {}).get("display_name", ""),
                "required_skills": ", ".join(detected_skills),
                "job_status": "Listed by API",
                "source": "Adzuna",
                "description": description,
                "salary_min": job.get("salary_min"),
                "salary_max": job.get("salary_max"),
                "job_url": job.get("redirect_url", ""),
                "date_posted": job.get("created", ""),
                "job_id": job.get("id", "")
            })


    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    print("Matching results reported:", data.get("count", 0))

    for job in data.get("results", []):
        description = job.get("description", "")

        detected_skills = [
            skill for skill in SKILLS
            if skill.lower() in description.lower()
        ]
        detected_skills = []

        for skill in SKILLS:
            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, description, re.IGNORECASE):
                detected_skills.append(skill)
        

        all_jobs.append({
            "job_title": job.get("title", ""),
            "job_role": role,
            "company": job.get("company", {}).get("display_name", ""),
            "location": job.get("location", {}).get("display_name", ""),
            "required_skills": ", ".join(detected_skills),
            "job_status": "Listed by API",
            "source": "Adzuna",
            "description": description,
            "salary_min": job.get("salary_min"),
            "salary_max": job.get("salary_max"),
            "job_url": job.get("redirect_url", ""),
            "date_posted": job.get("created", ""),
            "job_id": job.get("id", "")
        })

df = pd.DataFrame(all_jobs)

if not df.empty:
    df = df.drop_duplicates(subset=["job_id"])
    
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/jobs.csv", index=False)

    print("\nSuccessfully collected jobs!")
    print("Unique postings collected:", len(df))
    print("\nJobs by category:")
    print(df["job_role"].value_counts())
else:
    print("No jobs returned. Existing CSV was not changed.")
