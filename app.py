
import streamlit as st
from dotenv import load_dotenv
from pathlib import Path
from textwrap import dedent

import pandas as pd
import plotly.express as px

from modules.resume_parser import extract_resume_text, validate_upload
from modules.text_cleaner import clean_text
from modules.section_extractor import extract_sections
from modules.skill_extractor import extract_skills

from modules.job_matcher import (
    recommend_roles,
    recommend_roles_semantic,
    match_custom_description
)

from modules.skill_gap_analyzer import analyze_skill_gap
from modules.roadmap_generator import generate_roadmap
from modules.resume_scorer import score_resume
from modules.ai_feedback import generate_feedback
from modules.report_generator import create_pdf_report

from database.db import (
    init_db,
    save_analysis,
    get_history,
    delete_history,
    register_user,
    authenticate_user
)

from components.styles import apply_styles


# --------------------------------------------------
# ENVIRONMENT
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CareerLens AI | Resume Intelligence",
    page_icon="🎯",
    layout="wide"
)

apply_styles()
init_db()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "resume_name" not in st.session_state:
    st.session_state.resume_name = ""

if "user_id" not in st.session_state:
    st.session_state.user_id = "demo"

if "account_mode" not in st.session_state:
    st.session_state.account_mode = "Demo mode"


# --------------------------------------------------
# ACCOUNT MANAGEMENT
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 🎯 CareerLens AI")

    st.caption("Resume intelligence & career planning")

    st.divider()

    st.markdown("### 👤 Account")

    mode = st.radio(
        "Choose account option",
        ["Demo mode", "Login", "Create account"],
        key="account_mode"
    )

    if mode == "Login":

        st.markdown("#### Welcome back")

        with st.form("login_form"):

            username = st.text_input(
                "Username",
                placeholder="Enter your username"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            login_submit = st.form_submit_button(
                "Log in",
                use_container_width=True
            )

            if login_submit:

                if not username.strip() or not password:

                    st.error(
                        "Please enter username and password."
                    )

                elif authenticate_user(username, password):

                    st.session_state.user_id = username.strip().lower()

                    st.success("Login successful!")

                    st.rerun()

                else:

                    st.error(
                        "Invalid username or password."
                    )

    elif mode == "Create account":

        st.markdown("#### ✨ Create your account")

        with st.form("create_account_form"):

            new_user = st.text_input(
                "Choose username",
                placeholder="Enter a username"
            )

            new_pass = st.text_input(
                "Create password",
                type="password",
                placeholder="Minimum 8 characters"
            )

            confirm_pass = st.text_input(
                "Confirm password",
                type="password",
                placeholder="Enter password again"
            )

            create_submit = st.form_submit_button(
                "Create account",
                use_container_width=True
            )

            if create_submit:

                if not new_user.strip():

                    st.error("Username cannot be empty.")

                elif len(new_pass) < 8:

                    st.error(
                        "Password must contain at least 8 characters."
                    )

                elif new_pass != confirm_pass:

                    st.error("Passwords do not match.")

                else:

                    ok, msg = register_user(
                        new_user.strip(),
                        new_pass
                    )

                    if ok:

                        st.success(msg)

                        st.info(
                            "Please select Login to sign in."
                        )

                    else:

                        st.error(msg)

    else:

        st.session_state.user_id = "demo"

        st.info(
            "You are using the application in demo mode."
        )

    st.caption(
        "Current profile: " + st.session_state.user_id
    )

    if (
        st.session_state.user_id != "demo"
        and st.button("Log out", use_container_width=True)
    ):

        st.session_state.user_id = "demo"
        st.session_state.analysis = None
        st.session_state.resume_name = ""
        st.session_state.account_mode = "Demo mode"

        st.rerun()

    st.divider()

    # --------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------

    st.markdown("### 🧭 NAVIGATION")

    page = st.radio(
        "Navigate",
        [
            "Dashboard",
            "Analyze Resume",
            "Job Recommendations",
            "Skill Gap & Roadmap",
            "Resume Improvement",
            "Analysis History",
            "About Project"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption(
        "Your resume is processed locally. "
        "Analysis history stores summary information, "
        "not the original resume."
    )





# --------------------------------------------------
# HERO TEST
# --------------------------------------------------

st.markdown(
    "<h1 style='color:red;'>HTML TEST</h1>",
    unsafe_allow_html=True
)



    


# --------------------------------------------------
# COMMON FUNCTION
# --------------------------------------------------

def need_analysis():

    if not st.session_state.analysis:

        st.info(
            "Upload and analyze a resume first from "
            "**Analyze Resume**."
        )

        return False

    return True


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.subheader("Your career dashboard")

    if need_analysis():

        a = st.session_state.analysis

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Resume quality",
            f"{a['quality']['score']} / 100"
        )

        c2.metric(
            "Skills detected",
            len(a["skills"])
        )

        c3.metric(
            "Top role match",
            f"{a['roles'][0]['match_score']}%"
            if a["roles"] else "—"
        )

        st.markdown("### Top career matches")

        df = pd.DataFrame(a["roles"][:5])

        if not df.empty:

            fig = px.bar(
                df,
                x="match_score",
                y="role",
                orientation="h",
                range_x=[0, 100],
                labels={
                    "match_score": "Match score",
                    "role": "Job role"
                },
                color="match_score",
                color_continuous_scale="Blues"
            )

            fig.update_layout(
                paper_bgcolor="#081426",
                plot_bgcolor="#10243d",
                font_color="#E9D5FF"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.markdown("### Skills found")

        st.write(
            ", ".join(a["skills"])
            if a["skills"]
            else "No dictionary skills detected."
        )

    else:

        st.markdown("#### Start with a resume analysis")

        st.write(
            "Upload a PDF or DOCX resume to see skill insights, "
            "role recommendations and a personalized learning roadmap."
        )

        st.info(
            "Tip: Use a text-based PDF. Scanned/image-only PDFs "
            "need OCR before their text can be analyzed."
        )


# --------------------------------------------------
# ANALYZE RESUME
# --------------------------------------------------

elif page == "Analyze Resume":

    st.subheader("Analyze your resume")

    uploaded = st.file_uploader(
        "Choose your resume",
        type=["pdf", "docx"],
        help="Maximum file size: 5 MB. Original file is not saved permanently."
    )

    semantic_mode = st.checkbox(
        "Use advanced semantic matching "
        "(requires optional sentence-transformers package)",
        value=False
    )

    job_data = pd.read_csv(
        Path("data/job_roles.csv")
    )

    target = st.selectbox(
        "Optional target job role",
        ["Auto-detect / recommend roles"]
        + job_data["role"].tolist()
    )

    if uploaded:

        st.caption(
            f"Uploaded: **{uploaded.name}** · "
            f"{uploaded.size / 1024:.1f} KB"
        )

        if st.button(
            "✨ Analyze my resume",
            type="primary",
            use_container_width=True
        ):

            try:

                validate_upload(uploaded)

                with st.spinner(
                    "Extracting and analyzing resume content..."
                ):

                    raw = extract_resume_text(uploaded)

                    cleaned = clean_text(raw)

                    sections = extract_sections(raw)

                    skills = extract_skills(raw)

                    if semantic_mode:

                        roles = recommend_roles_semantic(
                            raw,
                            skills
                        )

                    else:

                        roles = recommend_roles(
                            raw,
                            skills
                        )

                    quality = score_resume(
                        raw,
                        sections,
                        skills
                    )

                    analysis = {
                        "text": raw,
                        "cleaned_text": cleaned,
                        "sections": sections,
                        "skills": skills,
                        "roles": roles,
                        "quality": quality,
                        "target": target,
                        "filename": uploaded.name
                    }

                    if target != "Auto-detect / recommend roles":

                        analysis["gap"] = analyze_skill_gap(
                            skills,
                            target
                        )

                        analysis["roadmap"] = generate_roadmap(
                            analysis["gap"]["missing_required"]
                            + analysis["gap"]["missing_preferred"]
                        )

                    else:

                        analysis["gap"] = None
                        analysis["roadmap"] = []

                    st.session_state.analysis = analysis

                    st.session_state.resume_name = uploaded.name

                    save_analysis(
                        uploaded.name,
                        quality["score"],
                        len(skills),
                        roles[:3],
                        st.session_state.user_id
                    )

                st.success(
                    "Resume analysis completed successfully!"
                )

            except Exception as e:

                st.error(
                    f"Resume analysis failed: {e}"
                )

    # RESULTS

    if st.session_state.analysis:

        a = st.session_state.analysis

        st.divider()

        st.markdown("### Analysis results")

        x, y, z = st.columns(3)

        x.metric(
            "Quality score",
            f"{a['quality']['score']}/100"
        )

        y.metric(
            "Skills found",
            len(a["skills"])
        )

        z.metric(
            "Recommended roles",
            len(a["roles"])
        )

        st.markdown("#### Extracted skills")

        if a["skills"]:

            st.write(
                " · ".join(
                    f"`{skill}`"
                    for skill in a["skills"]
                )
            )

        else:

            st.warning(
                "No known skills detected. Check the extracted text."
            )

        with st.expander("View extracted resume text"):

            st.text_area(
                "Resume text",
                a["text"],
                height=250
            )

        with st.expander("Detected resume sections"):

            for key, value in a["sections"].items():

                st.markdown(
                    f"**{key.replace('_', ' ').title()}**"
                )

                st.write(
                    value if value else "Not detected"
                )

        st.markdown("#### Resume quality feedback")

        for item in a["quality"]["feedback"]:

            st.write("• " + item)

        report = create_pdf_report(a)

        st.download_button(
            "⬇ Download analysis report (PDF)",
            report,
            file_name="resume_analysis_report.pdf",
            mime="application/pdf"
        )


# --------------------------------------------------
# JOB RECOMMENDATIONS
# --------------------------------------------------

elif page == "Job Recommendations":

    st.subheader("Recommended career paths")

    if need_analysis():

        a = st.session_state.analysis

        df = pd.DataFrame(a["roles"])

        st.caption(
            "Scores are estimates based on text similarity "
            "and identified skills, not hiring probabilities."
        )

        st.dataframe(
            df[
                [
                    "role",
                    "match_score",
                    "matched_skills",
                    "missing_required"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        fig = px.bar(
            df.head(10),
            x="match_score",
            y="role",
            orientation="h",
            range_x=[0, 100],
            labels={
                "match_score": "Match score",
                "role": "Role"
            },
            color="match_score",
            color_continuous_scale="Blues"
        )

        fig.update_layout(
            paper_bgcolor="#081426",
            plot_bgcolor="#10243d",
            font_color="#E9D5FF"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.markdown("### Compare with a custom job description")

        jd = st.text_area(
            "Paste job description",
            height=150,
            placeholder="Paste the complete job description here..."
        )

        if st.button("Compare resume with this job"):

            if jd.strip():

                score = match_custom_description(
                    a["text"],
                    jd
                )

                st.metric(
                    "Custom job similarity",
                    f"{score}%"
                )

            else:

                st.warning(
                    "Please paste a job description first."
                )


# --------------------------------------------------
# SKILL GAP AND LEARNING ROADMAP
# --------------------------------------------------

elif page == "Skill Gap & Roadmap":

    st.subheader(
        "Skill gap analysis & learning roadmap"
    )

    if need_analysis():

        a = st.session_state.analysis

        role_names = [
            role["role"]
            for role in a["roles"]
        ]

        selected = st.selectbox(
            "Choose a target role",
            role_names
        )

        gap = analyze_skill_gap(
            a["skills"],
            selected
        )

        m1, m2, m3 = st.columns(3)

        m1.metric(
            "Required skills matched",
            f"{gap['coverage']}%"
        )

        m2.metric(
            "Missing required",
            len(gap["missing_required"])
        )

        m3.metric(
            "Preferred gaps",
            len(gap["missing_preferred"])
        )

        left, right = st.columns(2)

        with left:

            st.markdown("#### Skills you have")

            st.success(
                ", ".join(gap["matched"])
                if gap["matched"]
                else "No required skills matched yet."
            )

        with right:

            st.markdown("#### Skills to develop")

            st.warning(
                ", ".join(gap["missing_required"])
                if gap["missing_required"]
                else "All listed required skills were detected."
            )

        roadmap = generate_roadmap(
            gap["missing_required"]
            + gap["missing_preferred"]
        )

        st.markdown("### Suggested learning roadmap")

        if roadmap:

            for item in roadmap:

                with st.expander(
                    f"{item['week']} · {item['skill']}"
                ):

                    st.write(item["goal"])

                    st.write(
                        "**Practice:** " + item["practice"]
                    )

                    if item["resource"]:

                        st.write(
                            "**Learning resource:** "
                            + item["resource"]
                        )

        else:

            st.success(
                "No skill gaps found in this starter role dataset."
            )

        st.caption(
            "A missing keyword does not prove that you lack a skill. "
            "It may simply not be stated in your resume."
        )


# --------------------------------------------------
# RESUME IMPROVEMENT
# --------------------------------------------------

elif page == "Resume Improvement":

    st.subheader("Resume improvement assistant")

    if need_analysis():

        a = st.session_state.analysis

        st.write(
            "Use these suggestions to make your resume clearer "
            "and more relevant. Review every change for accuracy."
        )

        for item in a["quality"]["feedback"]:

            st.write("• " + item)

        st.markdown("### Optional Gemini feedback")

        st.caption(
            "Add GEMINI_API_KEY to your local .env file "
            "to enable generated feedback. "
            "The application works without it."
        )

        if st.button("Generate AI feedback"):

            with st.spinner("Preparing feedback..."):

                feedback = generate_feedback(
                    a["text"],
                    a["roles"][:3]
                )

            st.write(feedback)


# --------------------------------------------------
# ANALYSIS HISTORY
# --------------------------------------------------

elif page == "Analysis History":

    st.subheader("Recent analysis history")

    history = get_history(
        st.session_state.user_id
    )

    if history:

        st.dataframe(
            pd.DataFrame(
                history,
                columns=[
                    "ID",
                    "Date",
                    "Resume filename",
                    "Quality score",
                    "Skills found",
                    "Top recommendations"
                ]
            ),
            use_container_width=True,
            hide_index=True
        )

        selected_id = st.number_input(
            "Enter record ID to delete",
            min_value=1,
            step=1
        )

        if st.button("Delete selected history record"):

            delete_history(int(selected_id))

            st.success("History record deleted.")

            st.rerun()

    else:

        st.info(
            "No saved analyses yet. "
            "Run an analysis to create a history entry."
        )


# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

elif page == "About Project":

    st.subheader("About CareerLens AI")

    st.write(
        "CareerLens AI is an educational NLP application "
        "that extracts resume information, identifies job-related "
        "skills, compares resumes with role requirements "
        "and suggests learning topics."
    )

    st.markdown("### Algorithms used")

    st.markdown(
        """
        - **Keyword matching:** Identifies skills from a controlled dictionary.
        - **TF-IDF:** Converts resume and job descriptions into weighted text vectors.
        - **Cosine similarity:** Measures similarity between text vectors.
        - **Skill-gap analysis:** Compares detected skills with role requirements.
        - **Rule-based roadmap:** Maps missing skills to learning topics.
        """
    )

    st.info(
        "This application is for career guidance and education. "
        "It must not be used as an automated hiring or rejection system."
    )
