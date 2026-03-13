# 🧠 AI Research & Knowledge Hub

A Streamlit-based internal AI assistant that helps enterprise employees quickly retrieve and understand knowledge from internal documents.

## Features
- Upload & ingest company knowledge base (PDF, TXT, MD)
- Retrieve precise answers using RAG (Retrieval-Augmented Generation)
- Simplify responses via LLM rephrasing
- Route unresolved questions to appropriate teams
- Audio summaries for quick review

---

## 🚀 Setup

```bash
git clone <repo-url>
cd ai-knowledge-hub
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
