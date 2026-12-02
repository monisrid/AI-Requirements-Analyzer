import streamlit as st
from groq import Groq
import os
client = Groq(api_key=st.secrets["BA_API"])
st.set_page_config(
    page_title="AI Requirements Analyzer",
    page_icon="📋",
    layout="wide"
)

st.title("AI-Powered Requirements Analyzer")

st.write(
    "Transform unstructured stakeholder feedback "
    "into structured Business Analysis requirements."
)

st.divider()

st.subheader("Enter Stakeholder Notes")

stakeholder_notes = st.text_area(
    "Paste your stakeholder feedback below:",
    height=200,
    placeholder="Example: 10-12 patients out of 40-50 do not show up daily..."
)

if st.button("Analyse Requirements"):

    if stakeholder_notes.strip() == "":
        st.warning("Please enter stakeholder notes first.")

   
    else:
        prompt = f"""
        You are an experienced Business Analyst.

        Analyse the stakeholder notes below.

        Follow these rules:
        1. Do not invent requirements.
        2. Separate explicit requirements from derived requirements.
        3. Identify functional and non-functional requirements.
        4. Identify actual conflicts only when stakeholders give
           contradictory instructions.
        5. Separate risks and constraints from conflicts.
        6. Identify missing information.
        7. Mark unclear items as [NEEDS CLARIFICATION].
        8. Provide a rationale for each derived requirement.

        Return the analysis using these headings:

        A. Problem Statement
        B. Explicit Functional Requirements
        C. Derived Functional Requirements
        D. Non-Functional Requirements
        E. Conflicts
        F. Risks and Constraints
        G. Missing Information
        H. Questions for Stakeholders

        Stakeholder Notes:
        {stakeholder_notes}
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are an experienced Business Analyst."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        st.subheader("Requirements Analysis")
        st.write(response.choices[0].message.content)

