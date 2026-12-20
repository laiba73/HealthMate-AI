# 🩺 HealthMate AI

An AI virtual health assistant built with Groq LLMs and Streamlit that answers general health
questions, explains medical reports in simple language, and creates medication schedules.

🔗 **Live demo:** https://healthmate-ai-123.streamlit.app/

## Problem
Many people in small cities and rural areas cannot reach a doctor quickly. They struggle to
understand medical reports and forget when to take their medicines.

## Features
- 💬 **Health Q&A:** simple answers to general health questions (with chat history)
- 📄 **Report Explainer:** paste text or upload a PDF, get plain-language explanation,
  abnormal values flagged, and questions to ask your doctor
- 💊 **Medication Planner:** turns doctor's instructions into a morning/afternoon/night
  schedule (doses are never changed) with download option
- 🚨 **Emergency detection** and 🇵🇰 **Urdu support**

## Safety
- Never diagnoses or prescribes doses
- Low temperature (0.3) for careful answers
- Disclaimer on every page and a reminder in every answer
- No user data is stored

## Tech Stack
Python, Streamlit, Groq API (Llama 3.3 70B), pypdf, GitHub, Streamlit Community Cloud

## Run locally
    pip install -r requirements.txt
    export GROQ_API_KEY="your_key"
    streamlit run app.py

## Team
1. Laiba
2. Hamza Inam Ullah
3. Sohail Ahmed
4.Abdul Rasheed

## Disclaimer
HealthMate AI provides general information only and is not a substitute for professional
medical advice, diagnosis or treatment.
