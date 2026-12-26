
import json
from google import genai


def analyze_job_description(job_description, api_key):

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are a recruitment job-description analysis assistant.

Analyse the following job description.

JOB DESCRIPTION:
{job_description}

Return ONLY valid JSON using this exact structure:

{{
    "job_title": "Job title",
    "required_skills": ["skill1", "skill2"],
    "preferred_skills": ["skill3", "skill4"],
    "experience_required": "Experience requirement",
    "responsibilities": [
        "responsibility 1",
        "responsibility 2"
    ]
}}

Instructions:
- Extract only information supported by the job description.
- Do not invent skills or experience requirements.
- Keep required and preferred skills separate.
- If information is missing, use an empty string or empty list.
- Return valid JSON without Markdown formatting.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    result = json.loads(response.text)

    # Validate the expected structure
    expected_keys = [
        "job_title",
        "required_skills",
        "preferred_skills",
        "experience_required",
        "responsibilities"
    ]

    for key in expected_keys:
        if key not in result:
            raise ValueError(f"Missing field in AI response: {key}")

    if not isinstance(result["required_skills"], list):
        raise ValueError("Required skills must be a list.")

    if not isinstance(result["preferred_skills"], list):
        raise ValueError("Preferred skills must be a list.")

    if not isinstance(result["responsibilities"], list):
        raise ValueError("Responsibilities must be a list.")

    return result
