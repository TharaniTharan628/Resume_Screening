import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import PyPDF2

st.set_page_config(page_title="Resume Screening App", layout="centered")

st.title("Resume Screening Application")
st.write("Upload a resume and compare it with a job description.")

st.divider()

uploaded_file = st.file_uploader("Upload Resume(PDF)", type=["pdf"])

job_description = st.text_area("Paste Job description here", height=200)

def extract_text_from_pdf(pdf_file):
    text = ""
    reader = PyPDF2.PdfReader(pdf_file)
    for page in reader.pages:
        text += page.extract_text()
    return text

if st.button("Check Match"):
    if uploaded_file is None or job_description.strip() == "":
        st.warning("Please upload a resume and enter job description")
    else:
        resume_text = extract_text_from_pdf(uploaded_file)

    vectorizer = TfidfVectorizer(stop_words = "english")
    vectors = vectorizer.fit_transform([resume_text, job_description])

    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]
    match_percentage = round(similarity*100, 2)

    st.success(f"Match Score : {match_percentage}%")

    if match_percentage >= 75:
        st.write("Strong Match")
    elif match_percentage >= 50:
        st.write("Moderate Match")
    else:
        st.write("Weak Match")