import os
import streamlit as st
from dotenv import load_dotenv
import requests


st.set_page_config(
    page_title="Enterprise AI Knowledge Hub",
    page_icon="🏢",
    layout="wide"
)


load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("❌ Missing GROQ_API_KEY in .env file. Add it as GROQ_API_KEY=your_api_key_here")
    st.stop()


st.sidebar.title("🏢 Enterprise AI Knowledge Hub")

st.sidebar.markdown("### 📌 About")
st.sidebar.write(
    "This AI assistant helps employees quickly find information "
    "about company policies, onboarding, and project guidelines."
)

st.sidebar.markdown("### 📄 Documents Available")
st.sidebar.write("• Employee Onboarding Policy")
st.sidebar.write("• Leave Policy")
st.sidebar.write("• Project Guidelines")

st.sidebar.markdown("### 💡 Example Questions")
st.sidebar.write("• What is the leave policy?")
st.sidebar.write("• Who assigns initial tasks to new employees?")
st.sidebar.write("• What are the project guidelines?")
st.sidebar.write("• What happens during onboarding?")


st.title("🏢 Enterprise AI Knowledge Hub")

st.markdown(
    "Ask questions about **company policies, onboarding process, and project guidelines.**"
)


query = st.text_input(
    "Your question:",
    placeholder="e.g., What happens during day 3-5 of the first week?"
)

st.markdown("### 💬 Try asking:")

st.write("• What is the leave policy?")
st.write("• Who assigns initial tasks to new employees?")
st.write("• What are the project guidelines?")
st.write("• What happens during onboarding?")


API_URL = "https://api.groq.com/openai/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}


def query_groq(prompt):
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "system",
                "content": "You are an enterprise AI assistant that answers clearly and professionally using company knowledge."
            },
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.6,
        "max_tokens": 500
    }

    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)

        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"]
        else:
            return f"❌ API Error {response.status_code}: {response.text}"

    except Exception as e:
        return f"❌ Request failed: {e}"


if query:

    with st.spinner("🤖 AI is analyzing your question..."):
        answer = query_groq(query)

    st.markdown("### 💡 Response")
    st.success(answer)


st.markdown("---")
st.caption("🚀 Powered by Groq Llama-3 + Streamlit | Enterprise AI Knowledge Hub")