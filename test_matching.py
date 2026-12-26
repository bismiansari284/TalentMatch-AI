
from matching_engine import rank_candidates

# Job requirements
required_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Pandas"
]

# Run candidate matching
results = rank_candidates(
    required_skills,
    "data/sample_candidates.csv"
)

# Display results
print("\n===== TALENTMATCH AI RESULTS =====\n")

print(
    results[
        ["Name", "Skill Match (%)", "Skills"]
    ].to_string(index=False)
)
