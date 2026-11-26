"""Provider-agnostic LLM call. Keys come from Streamlit secrets or env, never the repo."""
import os, requests
import streamlit as st

def _secret(name):
    try:
        return st.secrets.get(name) or os.getenv(name)
    except Exception:
        return os.getenv(name)

def provider():
    if _secret("OPENAI_API_KEY"): return "openai"
    if _secret("ANTHROPIC_API_KEY"): return "anthropic"
    if _secret("GEMINI_API_KEY"): return "gemini"
    return None

def ask(prompt, system="You are an expert career coach for the Indian job market."):
    p = provider()
    if p == "openai":
        r = requests.post("https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {_secret('OPENAI_API_KEY')}"},
            json={"model": _secret("OPENAI_MODEL") or "gpt-4o-mini",
                  "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]}, timeout=90)
        r.raise_for_status(); return r.json()["choices"][0]["message"]["content"]
    if p == "anthropic":
        r = requests.post("https://api.anthropic.com/v1/messages",
            headers={"x-api-key": _secret("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01"},
            json={"model": _secret("ANTHROPIC_MODEL") or "claude-3-5-haiku-latest", "max_tokens": 1500,
                  "system": system, "messages": [{"role": "user", "content": prompt}]}, timeout=90)
        r.raise_for_status(); return r.json()["content"][0]["text"]
    if p == "gemini":
        m = _secret("GEMINI_MODEL") or "gemini-1.5-flash"
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
            params={"key": _secret("GEMINI_API_KEY")},
            json={"contents": [{"parts": [{"text": system + "\n\n" + prompt}]}]}, timeout=90)
        r.raise_for_status(); return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    return None
