

import streamlit as st
from pypdf import PdfReader
from google import genai
import os

# ---------- CONFIG ----------
# client = genai.Client(api_key=os.environ["AIzaSyBRnQ1ER1sVIXB59Bos7IM4-8XV-42Uu9I"])
client = genai.Client(
    api_key="AIzaSyBRnQ1ER1sVIXB59Bos7IM4-8XV-42Uu9I"
)

# OR: client = genai.Client(api_key="YOUR_API_KEY")

# ---------- FUNCTIONS ----------
def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def read_txt(file):
    return file.read().decode("utf-8")

def match_resume(resume_text, jd_text):
    prompt = f"""
You are an ATS system.

Compare the resume and job description.

Resume:
{resume_text}

Job Description:
{jd_text}

Provide:
1. Match percentage
2. Key strengths
3. Missing skills
4. Final hiring verdict
"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text

# ---------- UI ----------
st.set_page_config(page_title="Resume Matcher", layout="centered")
st.title("📄 Resume & Job Description Matcher")

resume_file = st.file_uploader(r"C:\Users\N0156\Desktop\resume_job_match\resume\resume_ai_engineer.pdf", type=["pdf"])
jd_file = st.file_uploader(r"C:\Users\N0156\Desktop\resume_job_match\job_description.txt", type=["pdf", "txt"])

if st.button("🔍 Match Resume"):
    if resume_file and jd_file:
        with st.spinner("Analyzing resume against JD..."):
            resume_text = read_pdf(resume_file)

            if jd_file.name.endswith(".pdf"):
                jd_text = read_pdf(jd_file)
            else:
                jd_text = read_txt(jd_file)

            result = match_resume(resume_text, jd_text)

        st.success("Analysis Complete!")
        st.markdown("### 📊 Match Result")
        st.write(result)
    else:
        st.warning("Please upload both Resume and Job Description")

