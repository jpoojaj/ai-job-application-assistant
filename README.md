# 🎯 AI Job Application Assistant

**Live demo:** https://pooja-ai-job-assistant.streamlit.app/

Paste a job description, upload your resume, and get:

- **Fit score (0-100)** from skill and keyword overlap, works with no API key
- **Matched and missing skills** at a glance
- **Tailored resume bullets and a cover letter** using an LLM (OpenAI, Anthropic or Gemini), grounded only in your resume

Built with Python and Streamlit. Designed for data and AI roles in the Indian market.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Enable AI writing
Add one key to `.streamlit/secrets.toml` locally, or to the app's Secrets on Streamlit Cloud. Never commit keys.
```toml
OPENAI_API_KEY = "..."      # or ANTHROPIC_API_KEY / GEMINI_API_KEY
```

## Structure
| File | Purpose |
|---|---|
| `app.py` | Streamlit UI |
| `scoring.py` | Offline fit scoring |
| `llm.py` | Provider-agnostic LLM client |

Author: Pooja J
