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

## Computational Resource Requirements

The AI and Data Science Job Dashboard is designed to operate efficiently on a standard laptop or desktop computer without requiring specialized computing infrastructure.

| Resource | Recommended Configuration |
|---|---|
| Processor | Dual-core CPU or higher |
| RAM | 4 GB minimum, 8 GB recommended |
| Storage | 1 GB available disk space |
| GPU | Not required |
| Software | Python, Pandas, Streamlit and Plotly |
| Network | Internet connection for API data collection |

**Data Analysis:** Python and Pandas are used for data cleaning, keyword extraction, skill frequency analysis, and data aggregation. Since the current dataset contains only 137 job records, the analysis requires relatively little processing power and memory.

**Dashboard Display:** Streamlit and Plotly provide interactive visualizations, charts, and filtering options through a web browser. The current dashboard can run locally without requiring cloud computing infrastructure.

**Scalability:** If the dataset grows significantly, additional CPU and memory resources may be required. Techniques such as caching, database integration, parallel processing, and cloud deployment can help improve performance and support larger datasets and multiple concurrent users.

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
## My Individual Contributions

This project was developed collaboratively as part of an academic group project. My primary responsibilities focused on data management, exploratory data analysis, skill extraction and data visualization.

- **Data Storage:** Managed and organized collected job market data in CSV format for further analysis.
- **Exploratory Data Analysis (EDA):** Used Python and Pandas to analyze job categories, hiring companies, geographical distributions and employment trends.
- **Skill Extraction:** Extracted relevant technical skills from job descriptions, including Python, Machine Learning, Artificial Intelligence, Generative AI and Large Language Models.
- **Skill Demand Analysis:** Analyzed skill frequencies to identify the most in-demand technical skills across AI Engineer, Data Scientist and Machine Learning Engineer roles.
- **Data Visualization:** Developed interactive charts using Plotly to communicate job market trends and analytical findings.

## Technical Skills Applied

- Python
- Pandas
- Exploratory Data Analysis (EDA)
- CSV Data Management
- Text Processing and Skill Extraction
- Statistical and Frequency Analysis
- Plotly
- Interactive Data Visualization

## Learning Outcomes

Through this project, I gained practical experience in transforming job market data into meaningful insights, identifying industry skill requirements and presenting analytical results through interactive visualizations.

## Project Acknowledgments

This repository is a fork of a collaborative academic group project. Credit is shared among the original project team members.

Original repository: [AI & Data Science Job Dashboard](https://github.com/sravyajasthi/ai-data-science-job-dashboard)


---

## Dashboard Screenshots

### 1. Dashboard Overview
![Dashboard Overview](images/dashboard_overview.png)

### 2. Job Opportunities by Category
![Job Category Distribution](images/job_category_distribution.png)

### 3. Location-Based Analysis
![Location Analysis](images/location_analysis.png)

### 4. Top In-Demand Technical Skills
![Technical Skills](images/top_technical_skills.png)

### 5. Top Hiring Companies
![Top Hiring Companies](images/top_hiring_companies.png)

### 6. Job Posting Details
![Job Posting Details](images/job_posting_details.png)

---

## Key Findings

- Total collected job records: 137
- Data Scientist: 59 records (43.1%)
- Machine Learning Engineer: 40 records (29.2%)
- AI Engineer: 38 records (27.7%)
- Identified frequently requested technical skills across AI and Data Science roles.
- Analyzed hiring companies and geographical job distributions.

**Data Source:** Adzuna API

**Note:** Results are based on the collected dataset rather than current live job market statistics.
