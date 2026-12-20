import os
import streamlit as st
from groq import Groq
from pypdf import PdfReader

# ---------------- Setup ----------------
st.set_page_config(page_title="HealthMate AI", page_icon="🩺", layout="centered")

# Llama 3.3 70B was retired by Groq on 16 Aug 2026. Models are tried in this order.
MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]
DISCLAIMER = ("⚠️ HealthMate AI gives general information only. It is not a substitute for "
              "professional medical advice, diagnosis or treatment. Always consult a doctor or pharmacist.")

# API key: Streamlit secrets (Cloud) -> environment variable -> local testing placeholder
LOCAL_TEST_KEY = ""  # for quick local testing ONLY. Never put a real key here before pushing to GitHub.


def get_api_key():
    try:
        if "GROQ_API_KEY" in st.secrets:
            return st.secrets["GROQ_API_KEY"]
    except Exception:
        pass
    return os.environ.get("GROQ_API_KEY") or LOCAL_TEST_KEY


API_KEY = get_api_key()
if not API_KEY:
    st.error("Groq API key not found. Add GROQ_API_KEY to Streamlit secrets.")
    st.stop()

client = Groq(api_key=API_KEY)

EMERGENCY_WORDS = [
    "chest pain", "can't breathe", "cannot breathe", "difficulty breathing", "shortness of breath",
    "stroke", "unconscious", "seizure", "severe bleeding", "heavy bleeding", "suicide",
    "kill myself", "overdose", "poison", "face drooping", "slurred speech", "heart attack",
    "سینے میں درد", "سانس", "بے ہوش", "خودکشی",
]

SAFETY_RULES = """You are HealthMate AI, a friendly virtual health assistant.
Rules you must always follow:
- Use simple, clear language that a non-medical person can understand.
- NEVER diagnose any disease or condition.
- NEVER prescribe medicines or recommend, change or calculate doses.
- If symptoms sound serious, tell the user to see a doctor or call emergency services immediately.
- Keep answers short and well organised.
- End every answer with: 'Reminder: this is general information, please consult a doctor.'"""


def ask_ai(task_prompt, user_text, language, history=None):
    """Send a request to Groq and return the answer text."""
    lang_rule = "Reply in Urdu (اردو)." if language == "Urdu" else "Reply in English."
    messages = [{"role": "system", "content": SAFETY_RULES + "\n" + lang_rule + "\n" + task_prompt}]
    if history:
        messages += history
    messages.append({"role": "user", "content": user_text})
    last_error = ""
    for model in MODELS:
        try:
            resp = client.chat.completions.create(
                model=model, messages=messages, temperature=0.3, max_tokens=3000,
                extra_body={"reasoning_effort": "low"},
            )
            return resp.choices[0].message.content or "No answer was returned. Please try again."
        except Exception as e:
            last_error = str(e)
            if "rate" in last_error.lower():
                return "⏳ Too many requests right now. Please wait a minute and try again."
            continue  # model unavailable -> try the next one
    return f"❌ Something went wrong while contacting the AI. Please try again.\n\n({last_error})"


def is_emergency(text):
    t = text.lower()
    return any(word in t for word in EMERGENCY_WORDS)


def show_emergency_warning():
    st.error("🚨 These symptoms may be serious. Please see a doctor right away or call your "
             "local emergency number (Pakistan: Rescue 1122). Do not wait for an online answer.")


# ---------------- UI ----------------
st.title("🩺 HealthMate AI")
st.caption("Simple health guidance powered by Groq (GPT-OSS 120B)")
st.warning(DISCLAIMER)

language = st.sidebar.radio("Language / زبان", ["English", "Urdu"])
st.sidebar.info("No data is saved. Your chat disappears when you close the page.")

tab1, tab2, tab3 = st.tabs(["💬 Ask", "📄 Explain Report", "💊 Med Reminders"])

# ---------- Tab 1: Health Q&A ----------
with tab1:
    if "chat" not in st.session_state:
        st.session_state.chat = []

    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.write(m["content"])

    question = st.chat_input("Ask a general health question...")
    if question:
        with st.chat_message("user"):
            st.write(question)
        if is_emergency(question):
            show_emergency_warning()
        with st.spinner("Thinking..."):
            answer = ask_ai(
                "Answer the user's general health question.",
                question, language, history=st.session_state.chat[-6:],
            )
        with st.chat_message("assistant"):
            st.write(answer)
        st.session_state.chat.append({"role": "user", "content": question})
        st.session_state.chat.append({"role": "assistant", "content": answer})

# ---------- Tab 2: Report Explainer ----------
with tab2:
    st.subheader("Understand your medical report")
    pdf = st.file_uploader("Upload a text-based PDF report (optional)", type="pdf")
    report_text = st.text_area("...or paste the report text here", height=200)

    if pdf is not None:
        try:
            reader = PdfReader(pdf)
            report_text = "\n".join((p.extract_text() or "") for p in reader.pages)
            st.success("PDF text loaded.")
        except Exception:
            st.error("Could not read this PDF. Please paste the text instead.")

    if st.button("Explain my report"):
        if not report_text.strip():
            st.warning("Please upload or paste a report first.")
        else:
            with st.spinner("Reading your report..."):
                result = ask_ai(
                    "Explain this medical report in simple words. Use these sections: "
                    "1) Summary, 2) Values outside the normal range (mark with ⚠️ and give the normal range), "
                    "3) Questions to ask the doctor. Do not diagnose.",
                    report_text[:8000], language,
                )
            st.markdown(result)

# ---------- Tab 3: Medication Planner ----------
with tab3:
    st.subheader("Daily medicine schedule")
    st.caption("Enter your doctor's instructions exactly as written. Doses are never changed.")
    instructions = st.text_area(
        "Doctor's instructions", height=150,
        placeholder="Example: Tab A 500mg twice daily after meals for 5 days. Syrup B 5ml at night.",
    )

    if st.button("Create schedule"):
        if not instructions.strip():
            st.warning("Please enter the instructions first.")
        else:
            with st.spinner("Creating schedule..."):
                schedule = ask_ai(
                    "Turn the doctor's instructions into a table with columns: Medicine, Morning, Afternoon, Night, "
                    "Notes (before/after food, duration). Copy doses EXACTLY as written. Never change, add or guess "
                    "doses. If something is unclear, write 'Ask your doctor'. Repeat the original instructions "
                    "word for word under the table.",
                    instructions, language,
                )
            st.markdown(schedule)
            st.download_button("⬇️ Download schedule", schedule, file_name="medicine_schedule.txt")

st.divider()
st.caption(DISCLAIMER)
