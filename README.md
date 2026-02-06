# 📄 Resume & Job Description Matcher (LLM-Powered)

An **LLM-based ATS-style Resume Matcher** that compares a candidate’s resume with a job description and provides an **intelligent match score, strengths, missing skills, and a hiring verdict**.

This project includes a **local web-based UI** designed for real-world recruiter and job-seeker workflows.

---

## 🚀 Key Features

- 📊 **ATS Match Percentage**  
  Calculates how closely a resume matches the job description.

- 🧠 **LLM-Powered Semantic Analysis**  
  Goes beyond keyword matching using NLP & LLM reasoning.

- ✅ **Key Strengths Identification**  
  Highlights skills and experiences that strongly align with the role.

- ❌ **Missing Skills Detection**  
  Identifies gaps based on job requirements.

- 🧑‍💼 **Final Hiring Verdict**  
  Clear decision such as *Proceed to Interview* or *Needs Improvement*.

- 🖥️ **User-Friendly Local UI**  
  Upload resume (PDF) and job description (TXT/PDF) with instant results.

---

## 🛠️ Tech Stack

- Python  
- Large Language Models (OpenAI / Gemini / similar)  
- Natural Language Processing (Semantic Similarity, Skill Extraction)  
- Streamlit / Gradio / Custom Local UI  
- PDF Parsing  
- ATS-style Scoring Logic  

---

## 🖼️ Project UI Screenshots

### 1️⃣ Resume & Job Description Upload Interface

Users can upload:
- Resume (PDF)
- Job Description (TXT / PDF)

The UI supports drag-and-drop and local file browsing.

![Resume Job Matcher UI](screenshots/ui_upload.png)

---

### 2️⃣ ATS Match Result & Hiring Verdict

The system generates:
- Match Percentage
- Key Strengths
- Missing Skills
- Final Hiring Verdict

![Match Result](screenshots/match_result.png)

---

## 📈 Sample Output

- **Match Percentage:** 95%  
- **Strengths:**  
  - Strong Python proficiency  
  - NLP & LLM experience  
  - Resume parsing & ATS-style matching  

- **Missing Skills:**  
  - Cloud deployment (optional skill)  

- **Final Verdict:** ✅ **Strong Proceed to Interview**

---

## 💡 Use Cases

- Job seekers optimizing resumes for ATS systems  
- Recruiters screening resumes efficiently  
- HR tech / ATS tool prototyping  
- LLM-based document comparison systems  

---

## ▶️ How to Run Locally

```bash
git clone https://github.com/your-username/resume-job-matcher.git
cd resume-job-matcher
pip install -r requirements.txt
python app.py
```

Open your browser to access the local UI.

---

## 📌 Future Improvements

- Cloud deployment (AWS / Azure / GCP)  
- Multi-resume batch comparison  
- Skill weighting & role-specific scoring  
- Export results as PDF  
- Resume improvement suggestions using LLMs  

---

## 🧠 Why This Project Matters

Traditional ATS systems rely heavily on keyword matching.  
This project demonstrates how **LLMs enable semantic understanding, reasoning, and explainability** in modern hiring workflows.
