import streamlit as st
import pandas as pd
import nltk
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from PyPDF2 import PdfReader
import docx

# Function to extract text from PDF
def extract_text_from_pdf(file):
    text = ""
    pdf_reader = PdfReader(file)
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    return text.strip()

# Function to extract text from DOCX
def extract_text_from_docx(file):
    text = ""
    doc = docx.Document(file)
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text.strip()

# Streamlit UI
st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload your Resume (PDF or DOCX)", type=["pdf", "docx"])

if uploaded_file is not None:
    if uploaded_file.type == "application/pdf":
        resume_text = extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        resume_text = extract_text_from_docx(uploaded_file)
    else:
        resume_text = ""

    if resume_text:
        st.subheader("✅ Extracted Resume Text:")
        st.text_area("Resume Content", resume_text, height=300)

        # Example: Compare resume text with job description
        job_desc = st.text_area("Paste Job Description Here")
        if st.button("Analyze"):
            if job_desc:
                vectorizer = CountVectorizer().fit_transform([resume_text, job_desc])
                similarity = cosine_similarity(vectorizer)[0][1] * 100
                st.success(f"🔍 Resume matches the Job Description by **{similarity:.2f}%**")
            else:
                st.warning("Please enter a Job Description to analyze.")
    else:
        st.error("⚠️ Could not extract any text from the resume. Try another file.")
