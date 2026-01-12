
This project is a machine learning-based Resume Screening application that compares a candidate’s resume with a job description and calculates a match score. The goal is to help recruiters and job seekers quickly assess how well a resume aligns with a given role.

---

## Features
- Upload resume in PDF format
- Paste job description text
- Calculates resume–job match percentage
- Displays match strength (Strong / Moderate / Weak)
- Simple and user-friendly web interface

---

## How It Works
1. Resume text is extracted from the uploaded PDF
2. Job description text is taken as input
3. Both texts are converted into numerical vectors using **TF-IDF**
4. **Cosine Similarity** is used to measure similarity
5. Final match score is displayed as a percentage

---

## Tech Stack
- Python
- Streamlit
- Scikit-learn
- PyPDF2
- Pandas

---

## Machine Learning Techniques Used
- TF-IDF Vectorization
- Cosine Similarity
- Basic NLP preprocessing

---
