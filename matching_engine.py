
import pandas as pd


def calculate_skill_match(required_skills, candidate_skills):
    """
    Calculate the percentage of required skills
    matched by a candidate.
    """

    required = {
        skill.strip().lower()
        for skill in required_skills
        if skill.strip()
    }

    candidate = {
        skill.strip().lower()
        for skill in candidate_skills.split(";")
        if skill.strip()
    }

    if not required:
        return 0

    matched = required.intersection(candidate)

    score = (len(matched) / len(required)) * 100

    return round(score, 2)


def rank_candidates(job_skills, csv_path):
    """
    Compare candidates against required job skills
    and return candidates sorted by skill match.
    """

    candidates = pd.read_csv(csv_path)

    results = []

    for _, candidate in candidates.iterrows():

        skill_score = calculate_skill_match(
            job_skills,
            candidate["skills"]
        )

        results.append({
            "Candidate ID": candidate["candidate_id"],
            "Name": candidate["name"],
            "Skills": candidate["skills"],
            "Experience": candidate["experience_years"],
            "Education": candidate["education"],
            "Skill Match (%)": skill_score
        })

    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        by="Skill Match (%)",
        ascending=False
    )

    return results_df
