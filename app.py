
import streamlit as st
from pathlib import Path
from google import genai

from matching_engine import rank_candidates
from job_analyzer import analyze_job_description


# =====================================
# 1. PAGE CONFIGURATION
# =====================================

# =====================================
# APPLICATION HEADER
# =====================================

col1, col2 = st.columns([4, 1])

with col1:
    st.title("🎯 TalentMatch AI")

    st.markdown(
        "#### AI-Powered Recruitment Assistant"
    )

    st.write(
        "Analyse job descriptions, discover matching candidates "
        "and generate evidence-based recruitment insights."
    )

with col2:
    st.metric(
        label="AI Assistant",
        value="Gemini",
        delta="Ready"
    )

st.divider()


# =====================================
# 2. JOB DESCRIPTION INPUT
# =====================================

st.header("1. Job Description Analyzer")

job_description = st.text_area(
    "Paste the complete job description",
    height=250,
    placeholder="Paste the job title, required skills, experience, responsibilities..."
)

if st.button("Analyse Job Description", type="primary"):

    if not job_description.strip():
        st.warning("Please paste a job description.")

    else:
        try:
            with st.spinner("Gemini is analysing the job description..."):

                job_data = analyze_job_description(
                    job_description,
                    st.secrets["GEMINI_API_KEY"]
                )

            if not job_data["required_skills"]:
                st.warning(
                    "No required skills were extracted. "
                    "Please review the job description."
                )

                st.session_state.pop("job_data", None)
                st.session_state.pop("matching_results", None)

            else:
                st.session_state["job_data"] = job_data
                st.session_state["job_description"] = job_description

                # Clear previous results
                st.session_state.pop("matching_results", None)
                st.session_state.pop("candidate_analysis", None)
                st.session_state.pop("analysed_candidate_id", None)

        except Exception as e:
            st.error(f"Job analysis failed: {e}")


# =====================================
# 3. DISPLAY EXTRACTED JOB INFORMATION
# =====================================

if "job_data" in st.session_state:

    job_data = st.session_state["job_data"]

    st.success("Job description analysed successfully!")

    st.subheader("Extracted Job Requirements")

    with st.container(border=True):

        st.markdown(
            f"### 💼 {job_data['job_title'] or 'Job Title Not Specified'}"
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Required Skills**")

            if job_data["required_skills"]:
                st.write(
                    " · ".join(job_data["required_skills"])
                )
            else:
                st.caption("Not specified")

        with col2:
            st.markdown("**Preferred Skills**")

            if job_data["preferred_skills"]:
                st.write(
                    " · ".join(job_data["preferred_skills"])
                )
            else:
                st.caption("Not specified")

        st.divider()

        st.markdown("**Experience Required**")

        st.info(
            job_data["experience_required"]
            if job_data["experience_required"]
            else "Not specified"
        )

        st.markdown("**Key Responsibilities**")

        if job_data["responsibilities"]:
            for responsibility in job_data["responsibilities"]:
                st.markdown(f"- {responsibility}")
        else:
            st.caption("No responsibilities extracted.")

    st.divider()


    # =================================
    # 4. AUTOMATIC CANDIDATE MATCHING
    # =================================

    st.header("2. Candidate Matching")

    if st.button("Find Matching Candidates", type="primary"):

        try:
            csv_path = (
                Path(__file__).parent
                / "data"
                / "sample_candidates.csv"
            )

            results = rank_candidates(
                job_data["required_skills"],
                csv_path
            )

            st.session_state["matching_results"] = results

            # Clear old candidate analysis
            st.session_state.pop("candidate_analysis", None)
            st.session_state.pop("analysed_candidate_id", None)

        except Exception as e:
            st.error(f"Candidate matching failed: {e}")



# =====================================
# 5. DISPLAY CANDIDATE SHORTLIST
# =====================================

if "matching_results" in st.session_state:

    results = st.session_state["matching_results"]
    job_data = st.session_state["job_data"]

    st.subheader("Candidate Shortlist")

    st.caption(
        f"Found {len(results)} candidates matching the job requirements."
    )

    # Display candidates in two-column cards
    for start in range(0, len(results), 2):

        columns = st.columns(2)

        for index, col in enumerate(columns):

            row_index = start + index

            if row_index >= len(results):
                continue

            candidate = results.iloc[row_index]

            with col:

                with st.container(border=True):

                    st.markdown(
                        f"### 👤 {candidate['Name']}"
                    )

                    st.caption(
                        f"Candidate ID: {candidate['Candidate ID']}"
                    )

                    score = float(candidate["Skill Match (%)"])

                    st.metric(
                        label="Skill Match",
                        value=f"{score:.1f}%"
                    )

                    st.progress(score / 100)

                    st.markdown("**Listed Skills**")

                    st.write(
                        candidate["Skills"].replace(";", " · ")
                    )

                    st.divider()

                    info1, info2 = st.columns(2)

                    info1.metric(
                        "Experience",
                        f"{candidate['Experience']} years"
                    )

                    info2.write("**Education**")
                    info2.write(candidate["Education"])

    # Display disclaimer AFTER all candidate cards
    st.caption(
        "Scores represent skill overlap only. "
        "They are not hiring recommendations or automatic rejection decisions."
    )

    st.divider()


    # =================================
    # 6. GEMINI CANDIDATE ANALYSIS
    # =================================

    st.header("3. Gemini AI Candidate Analysis")

    candidate_options = {
        f"{row['Name']} ({row['Candidate ID']})":
        row["Candidate ID"]
        for _, row in results.iterrows()
    }

    selected_candidate = st.selectbox(
        "Select a candidate",
        options=list(candidate_options.keys())
    )

    selected_id = candidate_options[selected_candidate]

    candidate = results[
        results["Candidate ID"] == selected_id
    ].iloc[0]

        # Selected Candidate Summary Card
    st.markdown("### Selected Candidate Profile")

    with st.container(border=True):

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Candidate",
            candidate["Name"]
        )

        col2.metric(
            "Skill Match",
            f"{candidate['Skill Match (%)']:.1f}%"
        )

        col3.metric(
            "Experience",
            f"{candidate['Experience']} years"
        )

        st.markdown("**Listed Skills**")
        st.write(candidate["Skills"].replace(";", " · "))

        st.markdown("**Education**")
        st.write(candidate["Education"])

    # Clear old analysis if another candidate is selected
    if st.session_state.get("analysed_candidate_id") != selected_id:
        st.session_state.pop("candidate_analysis", None)

    if st.button("Generate AI Analysis"):

        # Clear previous analysis before generating a new one
        st.session_state.pop("candidate_analysis", None)
        st.session_state.pop("analysed_candidate_id", None)

        prompt = f"""
You are TalentMatch AI, an AI-powered recruitment assistance tool.
Your role is to help human recruiters evaluate candidate profiles
against job requirements accurately and objectively.

Analyse the candidate using ONLY the information supplied below.

JOB TITLE:
{job_data["job_title"]}

ORIGINAL JOB DESCRIPTION:
{st.session_state["job_description"]}

REQUIRED SKILLS:
{", ".join(job_data["required_skills"])}

PREFERRED SKILLS:
{", ".join(job_data["preferred_skills"])}

CANDIDATE NAME:
{candidate["Name"]}

CANDIDATE SKILLS:
{candidate["Skills"]}

EXPERIENCE:
{candidate["Experience"]} years

EDUCATION:
{candidate["Education"]}

CALCULATED SKILL MATCH:
{candidate["Skill Match (%)"]}%

Generate the following five sections:

1. MATCHING SKILLS
   - List required skills explicitly present in the candidate profile.
   - Separately identify preferred skills present in the profile.

2. SKILL GAPS / UNLISTED SKILLS
   - Identify required skills not mentioned in the profile.
   - Identify preferred skills not mentioned in the profile.
   - Clearly state that an unlisted skill is not necessarily a missing ability.

3. PROFILE OBSERVATIONS
   - Summarise the candidate's listed skills, experience and education.
   - Compare stated experience with the job requirement, if available.
   - Explain the skill-match percentage.
   - Clearly separate profile facts from items requiring verification.

4. THREE TECHNICAL SCREENING QUESTIONS
   - Create three practical, role-specific questions.
   - Include questions that verify unlisted required skills.
   - Do not assume the candidate has professional project experience.
   - Ask questions that allow the candidate to demonstrate knowledge.

5. THREE RECRUITER SCREENING POINTS
   - Suggest specific points recruiters should verify.
   - Focus on relevant experience, practical skills and job requirements.
   - Avoid unnecessary or irrelevant observations.

STRICT RULES:
- Use only the supplied job description and candidate profile.
- Never invent skills, projects, achievements or employment history.
- Never assume that a listed skill proves professional experience.
- Never treat an unlisted skill as proof of inability.
- Keep required and preferred skills separate.
- Do not make hiring or rejection decisions.
- Do not infer protected personal characteristics.
- Treat the skill-match percentage as skill overlap only,
  NOT as an overall candidate suitability score.
- If information is unavailable, explicitly say "Not provided".
- Be concise, professional and evidence-based.
- Describe skills as "listed in the candidate profile",
  not as independently verified abilities.
- Do not describe experience as professional unless
  the candidate data explicitly confirms it.
- Do not assume the candidate's experience relates
  to the specific job responsibilities.
- Use neutral language when describing qualifications.
- Prefer scenario-based questions such as "How would you..."
  when practical experience has not been verified.
- Use "Describe a time you..." only when asking the
  candidate to provide evidence of previous experience.
"""

        try:
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            with st.spinner("Gemini is analysing the candidate..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            if response.text:
                st.session_state["candidate_analysis"] = response.text
                st.session_state["analysed_candidate_id"] = selected_id
            else:
                st.warning(
                    "Gemini could not generate an analysis. "
                    "Please try again."
                )

        except Exception:
            st.error(
                "Unable to generate AI analysis at the moment. "
                "Please check your internet connection or try again later."
            )



    # =================================
    # 7. DISPLAY AI ANALYSIS
    # =================================

    if (
        st.session_state.get("analysed_candidate_id") == selected_id
        and "candidate_analysis" in st.session_state
    ):

        st.divider()

        st.subheader("AI-Generated Candidate Insights")

        st.markdown(
            st.session_state["candidate_analysis"]
        )

        st.caption(
            "AI-generated insights are for recruiter assistance. "
            "Verify all information before making recruitment decisions."
        )
