import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()  # picks up HF_TOKEN from .env when running locally

from rag.coach import coach_response
from ats.parser import parse_resume
from ats.scorer import score_resume
from ats.report import generate_feedback

st.set_page_config(page_title="AI Interview Coach", page_icon=":briefcase:", layout="centered")

st.title("AI Interview Coach")

if not os.environ.get("HF_TOKEN"):
    st.warning(
        "HF_TOKEN is not set. Set it as an environment variable (or in a .env file locally) "
        "before using the chat coach or resume feedback features. "
        "Get a token at huggingface.co/settings/tokens."
    )

tab_coach, tab_ats = st.tabs(["Interview Coach", "ATS Resume Checker"])

# ---------------------------------------------------------------------------
# Tab 1: RAG Interview Coach
# ---------------------------------------------------------------------------
with tab_coach:
    st.caption("Practice interview questions and get coached feedback, grounded in prep material.")

    with st.sidebar:
        st.subheader("Generation settings")
        temperature = st.slider("Temperature", 0.0, 1.5, 0.7, 0.1)
        max_tokens = st.slider("Max response length (tokens)", 100, 600, 300, 50)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask a question or practice an answer...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    history = st.session_state.messages[:-1]  # prior turns, excluding current input
                    reply = coach_response(
                        user_input, history, temperature=temperature, max_tokens=max_tokens
                    )
                except Exception as e:
                    reply = f"Error calling the model: {e}"
                st.markdown(reply)

        st.session_state.messages.append({"role": "assistant", "content": reply})

# ---------------------------------------------------------------------------
# Tab 2: ATS Resume Checker
# ---------------------------------------------------------------------------
with tab_ats:
    st.caption("Upload your resume and paste a job description to check ATS match and get feedback.")

    uploaded_file = st.file_uploader("Upload resume (PDF or DOCX)", type=["pdf", "docx"])
    jd_text = st.text_area("Paste the job description", height=200)

    if st.button("Check ATS match", type="primary"):
        if not uploaded_file or not jd_text.strip():
            st.error("Please upload a resume and paste a job description.")
        else:
            with st.spinner("Parsing resume..."):
                resume_text = parse_resume(uploaded_file)

            with st.spinner("Scoring..."):
                result = score_resume(resume_text, jd_text)

            st.metric("Overall match score", f"{result['score'] * 100:.0f}%")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Keyword match", f"{result['keyword_score'] * 100:.0f}%")
            with col2:
                st.metric("Semantic similarity", f"{result['semantic_score'] * 100:.0f}%")

            st.subheader("Matched keywords")
            st.write(", ".join(result["matched_keywords"]) or "None found")

            st.subheader("Missing keywords")
            st.write(", ".join(result["missing_keywords"]) or "None — great coverage!")

            with st.spinner("Generating detailed feedback..."):
                try:
                    feedback = generate_feedback(result, resume_text, jd_text)
                    st.subheader("Feedback")
                    st.markdown(feedback)
                except Exception as e:
                    st.error(f"Could not generate feedback: {e}")
