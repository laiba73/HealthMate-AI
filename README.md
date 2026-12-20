HealthMate AI <img width="1280" height="640" alt="banner" src="https://github.com/user-attachments/assets/bf362b2b-4ce7-4be6-b51b-f06b109d1ee1" />


# 🩺 HealthMate AI

**An LLM-powered virtual health assistant that explains health information in simple language.**

🔗 **Live Demo:** https://healthmate-ai-123.streamlit.app

---

## Problem
In small cities and rural areas, people cannot reach a doctor quickly. As a result they:
- Cannot understand their medical and lab reports
- Search the internet and find confusing or frightening information
- Forget the timing and instructions of their medicines

## Solution
HealthMate AI is a simple web app that gives **safe, general health guidance in plain language** (English and Urdu) in seconds. It explains reports, answers questions, and turns doctor's instructions into an easy daily schedule, while never diagnosing or prescribing.

## Features
Features <img width="1280" height="720" alt="features" src="https://github.com/user-attachments/assets/c5a2de27-6a87-4e0e-91c9-bef36fbbe410" />


| Feature | What it does |
|---|---|
|  **Health Q&A** | Answers general health questions in simple words, with chat history |
|  **Report Explainer** | Paste text or upload a PDF; get a simple explanation, flagged abnormal values, and questions to ask the doctor |
|  **Medication Planner** | Converts doctor's instructions into a Morning / Afternoon / Night table (doses copied exactly, never changed) and a downloadable file |
|  **Emergency Detection** | Serious symptoms (e.g. chest pain) trigger an urgent warning to seek help (Rescue 1122) |
|  **Urdu Support** | Responses available in Urdu for wider accessibility |

## How It Works
Architecture(<img width="1500" height="520" alt="architecture" src="https://github.com/user-attachments/assets/ac99c6e9-6f2f-441b-98f5-9f2f37db7963" />



```mermaid
flowchart LR
    A[User Input] --> B[Streamlit UI<br/>3 Tabs]
    B --> C{Emergency<br/>keywords?}
    C -- Yes --> D[ Show urgent warning]
    C -- No --> E[Python function<br/>+ Safety system prompt]
    D --> E
    E --> F[Groq API<br/>GPT-OSS 120B]
    F --> G[Simple, safe answer<br/>+ reminder]
    G --> B
```

## App Screenshots
| Ask | Explain Report | Med Reminders |
|---|---|---|
| Ask <img width="801" height="888" alt="1" src="https://github.com/user-attachments/assets/a3f74ff5-aece-4eb0-a00a-0e313e61066f" />
 |  Report <img width="780" height="945" alt="2" src="https://github.com/user-attachments/assets/0ede1398-05aa-4918-8c9b-25c5afe26e30" />
| Meds <img width="1387" height="1221" alt="4" src="https://github.com/user-attachments/assets/50add95f-0798-487e-8206-0aaca94232ad" />
 |

##  AI Safety & Guardrails
- System prompt **forbids diagnosis and dose recommendations**
- Low temperature (**0.3**) for consistent, careful answers
- Medication planner **repeats doctor's instructions exactly**; unclear items say "Ask your doctor"
- Disclaimer on every page and a doctor-consultation reminder in every answer
- **No user data is stored**: nothing is saved to disk or a database
- API key kept in Streamlit Secrets, never in the repository

## Tech Stack
Python · Streamlit · Groq API (`openai/gpt-oss-120b`) · pypdf · GitHub · Streamlit Community Cloud

##  Run Locally
```bash
git clone https://github.com/<your-username>/healthmate-ai.git
cd healthmate-ai
pip install -r requirements.txt
export GROQ_API_KEY="your_key"      # Windows: set GROQ_API_KEY=your_key
streamlit run app.py
```

##  Impact
- Helps patients, families, and elderly users understand reports and medicines
- Fast responses thanks to Groq inference
- Free to run and easy to deploy

## Future Scope
RAG over trusted medical sources (FAISS) · OCR for image reports · more regional languages · voice input · real medication reminder notifications

## Team
1. Laiba
2. Hamza Inam Ullah
3. Sohail Ahmed
4.Abdul Rasheed

---
>  **Disclaimer:** HealthMate AI provides general information only and is not a substitute for professional medical advice, diagnosis or treatment. In an emergency, call your local emergency number.
