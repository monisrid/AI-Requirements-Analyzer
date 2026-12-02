import streamlit as st
from groq import Groq
import os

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
        st.write("Stakeholder notes received!")
        st.write(stakeholder_notes)
