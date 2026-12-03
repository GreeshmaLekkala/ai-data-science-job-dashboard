
import os
import requests
from dotenv import load_dotenv

# Load private credentials
load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

if not APP_ID or not APP_KEY:
    raise ValueError("Adzuna credentials are missing from .env")

url = "https://api.adzuna.com/v1/api/jobs/us/search/1"

params = {
    "app_id": APP_ID,
    "app_key": APP_KEY,
    "results_per_page": 5,
    "what": "data scientist",
    "content-type": "application/json"
}

response = requests.get(url, params=params, timeout=30)

print("HTTP Status:", response.status_code)

response.raise_for_status()

data = response.json()

print("Total matching jobs:", data.get("count", 0))

for job in data.get("results", []):
    print(
        job.get("title"),
        "|",
        job.get("company", {}).get("display_name"),
        "|",
        job.get("location", {}).get("display_name")
    )
