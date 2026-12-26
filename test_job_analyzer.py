
import streamlit as st
from job_analyzer import analyze_job_description

sample_job_description = """
Job Title: Python Developer

Experience: 1-3 years

Required Skills:
- Python
- SQL
- Pandas
- Machine Learning

Preferred Skills:
- TensorFlow
- Flask
- REST APIs

Responsibilities:
- Develop Python applications.
- Work with databases.
- Analyse and process datasets.
- Support machine learning projects.
"""

api_key = st.secrets["GEMINI_API_KEY"]

result = analyze_job_description(
    sample_job_description,
    api_key
)

print("\n===== JOB DESCRIPTION ANALYSIS =====\n")

for key, value in result.items():
    print(f"{key}: {value}")
