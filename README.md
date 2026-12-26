
# TalentMatch AI

### AI-Powered Recruitment Assistant

TalentMatch AI is a Python-based recruitment assistance prototype that helps recruiters analyse job descriptions, identify matching candidate profiles, and generate AI-powered recruitment insights.

The application combines rule-based skill matching with Google's Gemini API to support a more structured and explainable candidate screening workflow.

## Features

- **Job Description Analysis:** Uses Google Gemini to extract job titles, required skills, preferred skills, experience requirements, and responsibilities.
- **Candidate Matching:** Compares required job skills against candidate profiles using a rule-based matching algorithm.
- **Candidate Ranking:** Displays candidates in descending order of required-skill overlap.
- **Candidate Profiles:** Shows candidate information, including listed skills, experience, and education.
- **AI-Generated Insights:** Generates matching skills, unlisted skills, profile observations, technical screening questions, and recruiter screening points.
- **Error Handling:** Handles empty job descriptions and Gemini API failures with user-friendly messages.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Pandas

## Project Structure

```text
TalentMatchAI/
|
|-- .streamlit/
|   |-- secrets.toml (local configuration; not committed)
|
|-- data/
|   |-- sample_candidates.csv
|
|-- app.py
|-- app_backup.py
|-- job_analyzer.py
|-- matching_engine.py
|-- test_job_analyzer.py
|-- test_matching.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

Note: The .venv/ virtual environment and .streamlit/secrets.toml configuration file are local files and are excluded from Git using .gitignore.


## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd TalentMatchAI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create the file:

`.streamlit/secrets.toml`

Add your API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Do not commit your actual API key to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

## How It Works

1. The recruiter enters a job description.
2. Gemini analyses the description and extracts job requirements.
3. The matching engine compares required skills against the available candidate profiles.
4. Candidates are ranked according to their required-skill overlap.
5. The recruiter selects a candidate.
6. Gemini generates candidate-specific insights and screening questions.

## Matching Methodology

The current matching engine uses exact skill-name matching.

**Skill Match Formula:**

Skill Match (%) = (Number of matched required skills / Total required skills) × 100

Preferred skills are displayed separately and do not contribute to the current percentage.

## Current Limitations

- The prototype uses eight fictional sample candidate profiles stored in a CSV file.
- Candidate matching currently uses exact skill-name comparison.
- The system does not independently verify candidate skills or employment history.
- The skill-match percentage represents skill overlap only, not overall candidate suitability.
- Gemini-generated insights require human verification.
- The current prototype does not integrate with a live recruitment database or ATS.

## Responsible AI Approach

TalentMatch AI is designed as a recruiter-assistance tool rather than an automated hiring decision system.

It aims to:
- Maintain human involvement in recruitment decisions.
- Distinguish listed skills from verified abilities.
- Avoid treating unlisted skills as proof of inability.
- Avoid making automatic hiring or rejection decisions.
- Keep candidate analysis evidence-based.

## Future Scope

- Integration with existing recruitment management systems.
- Candidate resume parsing.
- Support for larger candidate databases.
- Improved skill matching using synonyms and semantic similarity.
- Recruiter feedback and shortlist management.
- Enhanced reporting and analytics.

## Project Status

Working prototype developed using Python, Streamlit, and Google Gemini API.
