#Use PDF resumes in ATS pipeline
from google import genai
import json
import os
from pypdf import PdfReader

client = genai.Client(api_key="Enter your api key")

def read_text_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

job_description = read_text_file(r"C:\Users\N0156\Desktop\resume_job_match\job_description.txt")
resume_folder = r"C:\Users\N0156\Desktop\resume_job_match\resume"

results = []

for resume_file in os.listdir(resume_folder):
    resume_path = os.path.join(resume_folder, resume_file)

    if resume_file.endswith(".pdf"):
        resume_text = read_pdf(resume_path)
    else:
        continue

    prompt = f"""
You are an ATS.

Resume:
{resume_text}

Job Description:
{job_description}

Return ONLY valid JSON:

{{
  "resume_file": "{resume_file}",
  "match_percentage": number,
  "final_verdict": string
}}
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    result=print(response.text)

# Rank results
ranked = sorted(results, key=lambda x: x["match_percentage"], reverse=True)

for r in ranked:
    print(f"{r['resume_file']} → {r['match_percentage']}%")
