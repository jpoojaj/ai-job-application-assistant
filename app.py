import streamlit as st
from pypdf import PdfReader
from scoring import score
import llm

st.set_page_config(page_title="AI Job Application Assistant", page_icon="🎯", layout="wide")
st.markdown("""<style>.stApp::before{content:"";position:fixed;top:0;left:0;right:0;bottom:0;z-index:999990;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='520' height='270'><text x='20' y='150' transform='rotate(-24 260 135)' font-family='Arial,sans-serif' font-size='18' font-weight='700' fill='%23333333' fill-opacity='0.38'>ProjectKits %C2%B7 For demo purposes only</text></svg>")}</style>""", unsafe_allow_html=True)
st.markdown("""<style>
.hero{padding:2rem;border-radius:18px;background:linear-gradient(135deg,#6C5CE7,#00B8D4);color:white;margin-bottom:1.5rem}
.hero h1{margin:0;font-size:2.2rem}.hero p{margin:.4rem 0 0;opacity:.95}
.pill{display:inline-block;padding:.2rem .7rem;margin:.15rem;border-radius:999px;font-size:.85rem}
.ok{background:#00b89433;color:#55efc4}.miss{background:#d6303133;color:#ff7675}
.pjwm{position:fixed;bottom:14px;right:16px;z-index:9999;background:rgba(15,20,36,.82);color:#fff;padding:6px 14px;border-radius:999px;font-size:12.5px;font-weight:600;letter-spacing:.03em;border:1px solid rgba(255,255,255,.25);font-family:Inter,system-ui,Segoe UI,Arial,sans-serif}
</style>
<div class="hero"><h1>🎯 AI Job Application Assistant</h1>
<p>Paste a job description. Get a fit score, skill gaps, tailored resume bullets and a cover letter. · Built by Pooja J</p></div><div class="pjwm">ProjectKits · For demo purposes only</div>""",
unsafe_allow_html=True)

with st.sidebar:
    st.header("Your profile")
    name = st.text_input("Name", "")
    up = st.file_uploader("Resume (PDF)", type="pdf")
    resume = st.text_area("...or paste resume text", height=200)
    if up:
        resume = "\n".join((pg.extract_text() or "") for pg in PdfReader(up).pages)
        st.success(f"Read {len(resume.split())} words from PDF")
    prov = llm.provider()
    st.caption(f"AI mode: {prov} " if prov else "AI mode: off (keyword scoring only). Add an API key in app secrets to enable bullets and cover letters.")

jd = st.text_area("Job description", height=260, placeholder="Paste the full job posting here")
if st.button("Analyze fit", type="primary", disabled=not (resume.strip() and jd.strip())):
    r = score(resume, jd)
    c1, c2 = st.columns([1, 2])
    c1.metric("Fit score", f"{r['score']}/100")
    c1.progress(r["score"] / 100)
    c2.markdown("**Matched skills**<br>" + "".join(f'<span class="pill ok">{s}</span>' for s in r["matched"]) if r["matched"] else "No listed skills matched.", unsafe_allow_html=True)
    c2.markdown("**Missing skills**<br>" + ("".join(f'<span class="pill miss">{s}</span>' for s in r["missing"]) or "None"), unsafe_allow_html=True)
    if r["keywords_missing"]:
        st.info("Keywords in the JD not in your resume: " + ", ".join(r["keywords_missing"]))
    if prov:
        with st.spinner("Writing tailored content..."):
            try:
                st.subheader("Tailored resume bullets")
                st.markdown(llm.ask(f"Resume:\n{resume[:6000]}\n\nJob description:\n{jd[:6000]}\n\nWrite 6 resume bullets tailored to this job using ONLY facts in the resume. No invented numbers or employers."))
                st.subheader("Cover letter")
                st.markdown(llm.ask(f"Candidate name: {name or 'the candidate'}\nResume:\n{resume[:6000]}\n\nJob description:\n{jd[:6000]}\n\nWrite a concise 200-word cover letter. Use only facts from the resume."))
            except Exception as e:
                st.error(f"AI request failed: {e}")
st.caption("Scores are heuristic guidance, not a hiring prediction.")
