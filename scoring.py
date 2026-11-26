"""Offline, keyword-based fit scoring. Works with no API key."""
import re
from collections import Counter

STOP = set("a an the and or of to in for with on at by from as is are be this that we you our your will can have has it its their they them us not but if into about across over per etc".split())

SKILLS = ["python","sql","excel","power bi","tableau","pandas","numpy","scikit-learn","machine learning","deep learning","tensorflow","pytorch","nlp","llm","genai","statistics","data visualization","etl","aws","azure","gcp","spark","docker","git","streamlit","flask","fastapi","a/b testing","forecasting","data cleaning","dashboard","kpi","analytics","regression","classification","transformers","rag","langchain"]

def tokens(text):
    return [w for w in re.findall(r"[a-zA-Z+#/.]{2,}", text.lower()) if w not in STOP]

def found_skills(text):
    t = text.lower()
    return {s for s in SKILLS if re.search(r"(?<![a-z])" + re.escape(s) + r"(?![a-z])", t)}

def score(resume, jd):
    rs, js = found_skills(resume), found_skills(jd)
    matched, missing = sorted(rs & js), sorted(js - rs)
    skill_pct = len(matched) / len(js) if js else 0.5
    jt = Counter(tokens(jd)); rt = set(tokens(resume))
    top = [w for w, _ in jt.most_common(40)]
    kw_pct = sum(w in rt for w in top) / len(top) if top else 0
    total = round(100 * (0.6 * skill_pct + 0.4 * kw_pct))
    return {"score": total, "matched": matched, "missing": missing,
            "keywords_missing": [w for w in top if w not in rt][:12]}
