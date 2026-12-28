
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
```
TalentMatch-AI/
|
|-- data/
|   |-- sample_candidates.csv
|
|-- app.py
|-- job_analyzer.py
|-- matching_engine.py
|-- test_job_analyzer.py
|-- test_matching.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```
Note: The .venv/ virtual environment and
.streamlit/secrets.toml configuration file
are created locally and excluded from Git
using .gitignore.


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bismiansari284/TalentMatch-AI.git
cd TalentMatch-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.streamlit` folder in the project directory.

Inside it, create a file named `secrets.toml`.

Add your Gemini API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Replace the placeholder with your own API key.

**Important:** Never commit or share your actual API key.

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

## How It Works

1. The recruiter enters a job description.
2. Gemini analyses the description and extracts job requirements.
3. The matching engine compares required skills against the available candidate profiles.
4. Candidates are ranked according to their required-skill overlap.
5. The recruiter selects a candidate.
6. Gemini generates candidate-specific insights and screening questions.

## Matching Methodology

TalentMatch AI currently uses a rule-based approach to compare candidate skills with the required skills extracted from a job description.

### Skill Match Formula

```text
Skill Match (%) =
(Number of matched required skills / Total required skills) * 100
```

### Example

If a job requires four skills and a candidate profile lists three of them:

```text
Skill Match = (3 / 4) * 100 = 75%
```

### Important Notes

- Only required skills contribute to the match percentage.
- Preferred skills are displayed separately.
- Matching currently uses exact skill-name comparison.
- The percentage represents skill overlap only; it does not indicate overall candidate suitability or guarantee job performance.
- Candidate skills and experience are not independently verified.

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

TalentMatch AI is a working prototype developed using Python, Streamlit, Google Gemini API, and Pandas.

### Implemented Features

- Job description analysis using Google Gemini.
- Extraction of job titles, required skills, preferred skills, experience requirements, and responsibilities.
- Rule-based candidate skill matching and ranking.
- Candidate profile selection and display.
- AI-generated candidate insights and screening questions.
- Basic error handling for empty inputs and API failures.

### Current Scope

The prototype uses eight fictional candidate profiles stored in a CSV file. It demonstrates the core workflow of AI-assisted recruitment analysis and recruiter-support insights.

The application is not a production recruitment system and does not make automated hiring or rejection decisions.
