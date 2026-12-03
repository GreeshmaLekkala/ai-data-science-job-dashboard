# AI & Data Science Job Dashboard 📊

An interactive dashboard for exploring AI and Data Science job postings, analyzing technical skills, and understanding job-market trends using Python and Streamlit.

## 🚀 Project Overview

This project collects job-posting data from the Adzuna API and analyzes three job categories:

- AI Engineer
- Data Scientist
- Machine Learning Engineer

The dashboard helps users explore collected job records, frequently detected technical skills, company distribution, and job locations.

## ✨ Features

- Job-posting collection through the Adzuna API
- Job-category analysis
- Top three detected skills for each category
- Company distribution and location analysis
- Interactive filters for job category, company, and location
- Job details including salary information and source links
- Duplicate job-ID removal during data collection

## 📈 Dataset Summary

The current collected dataset contains:

| Metric | Value |
|---|---:|
| Unique job records | 137 |
| Unique companies | 63 |
| Job categories | 3 |

### Top Detected Skills

| Job Category | Frequently Detected Skills |
|---|---|
| AI Engineer | Large Language Models, Generative AI |
| Data Scientist | Machine Learning, Python, Statistics |
| Machine Learning Engineer | Machine Learning, Generative AI, Large Language Models |

*Skill counts are based on unique job descriptions and keyword detection. They do not necessarily represent explicitly stated employer requirements.*

## 🛠️ Technology Stack

- Python
- Pandas
- Streamlit
- Plotly
- Adzuna API

## 📂 Project Structure

```text
ai-data-science-job-dashboard/
├── app.py
├── fetch_jobs.py
├── analyze_skills.py
├── check_data.py
├── test_adzuna.py
├── data/
│   └── jobs.csv
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sravyajasthi/ai-data-science-job-dashboard.git
cd ai-data-science-job-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🔑 API Configuration

To collect fresh data, configure your Adzuna API credentials using environment variables:

- `ADZUNA_APP_ID`
- `ADZUNA_APP_KEY`

Keep API credentials private. Never commit `.env` files or API keys to GitHub.

The dashboard can display the committed CSV dataset without making a new API request.

## ⚠️ Data Limitations

- The current dataset contains 137 collected unique job records, not a verified count of all active vacancies.
- Job descriptions may contain repeated or incomplete information.
- Skills are detected using keyword matching.
- Job listings are not independently verified as currently open.

## 🔮 Future Improvements

- Automated data refresh
- Improved skill extraction and synonym normalization
- Validation of active job listings
- Database integration
- Additional job categories and advanced analytics

## 👩‍💻 Author

**Sravya Jasti**

GitHub: https://github.com/sravyajasthi

---

*Group 3 Project — AI and Data Science Job Dashboard*
