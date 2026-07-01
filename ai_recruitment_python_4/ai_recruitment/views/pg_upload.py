import streamlit as st
import pandas as pd
from datetime import datetime
from core.ui import page_header, empty_state
from core.icons import icon
from core.state import ingest_dataframe, full_config, log
from core.sample_data import template_csv, SAMPLE_ROWS
from core.scoring import score_all


def render():
    page_header("upload", "Upload Candidates", "Import a candidate CSV, set your criteria, and run AI scoring.")

    # Upload zone
    up = st.file_uploader("Drag and drop a candidate CSV here", type=["csv"], label_visibility="collapsed")
    cdl, cload = st.columns(2)
    with cdl:
        st.download_button("Download blank template (format example only)", data=template_csv(), file_name="candidate_template.csv", mime="text/csv", use_container_width=True)
    with cload:
        if st.button("Load sample data instead", use_container_width=True):
            st.session_state.df = [dict(r) for r in SAMPLE_ROWS]
            st.session_state.last_upload_name = "sample"
            log("sample_loaded", f"{len(SAMPLE_ROWS)} demo rows loaded", "success")
            st.rerun()

    if up is not None:
        try:
            df = pd.read_csv(up)
            st.info(f"Step 1 — CSV read: **{len(df)} rows**, {len(df.columns)} columns found.")
            rows, detected = ingest_dataframe(df)
            # New file? clear any old scored/sample results so nothing stale lingers.
            if st.session_state.get("last_upload_name") != up.name:
                st.session_state.scored = []
                st.session_state.focus_candidate = None
            st.session_state.df = rows
            st.session_state.last_upload_name = up.name
            if len(rows) < len(df):
                st.warning(f"Note: {len(df) - len(rows)} row(s) were skipped because they had a blank 'name' field.")
            st.success(f"Step 2 — Loaded **{len(rows):,} candidates** · {len(detected)} columns auto-detected")
            st.markdown(
                '<div style="display:flex;flex-wrap:wrap;gap:6px;margin:8px 0;">'
                + "".join(f'<span class="tag">{k} ← {v}</span>' for k, v in detected.items())
                + "</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Could not read CSV: {e}")

    df = st.session_state.df
    if not df:
        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
        empty_state("upload", "No candidates loaded yet", "Drag in a CSV above, or load the sample data to try it instantly.")
        return

    st.markdown(f'<div style="font-size:13px;color:#8b93a7;margin:6px 0 2px;">{len(df):,} candidates loaded and ready to score.</div>', unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    # Search criteria
    st.markdown('<div style="font-size:15px;font-weight:700;color:#fff;margin-bottom:10px;">Search Criteria</div>', unsafe_allow_html=True)
    s = st.session_state.search
    c1, c2 = st.columns(2)
    with c1:
        s["keywords"] = st.text_input("Keywords (comma-separated)", value=s.get("keywords", ""), placeholder="python, automation, streamlit")
        s["target_countries"] = st.text_input("Target countries (comma-separated)", value=s.get("target_countries", ""), placeholder="India, Pakistan, Philippines")
        cc1, cc2 = st.columns(2)
        with cc1:
            s["min_rate"] = st.number_input("Min rate ($/hr)", value=int(s.get("min_rate", 5)), min_value=0)
        with cc2:
            s["max_rate"] = st.number_input("Max rate ($/hr)", value=int(s.get("max_rate", 35)), min_value=0)
    with c2:
        s["min_job_success"] = st.slider("Min Job Success Score (%)", 0, 100, int(s.get("min_job_success", 80)))
        eng = ["Basic", "Conversational", "Fluent", "Native or Bilingual"]
        s["min_english"] = st.selectbox("Min English level", eng, index=eng.index(s.get("min_english", "Conversational")))
        tt = ["Any", "Freelancer", "Agency"]
        s["talent_type"] = st.selectbox("Talent type", tt, index=tt.index(s.get("talent_type", "Any")))
        limit_on = st.checkbox("Limit how many to score", value=False, help="Off = score every candidate in the file (recommended).")
        if limit_on:
            s["max_results"] = st.number_input("Max candidates to score", min_value=1, value=min(int(s.get("max_results", 500)), len(df)))
        else:
            s["max_results"] = len(df)  # score ALL rows in the file
    st.session_state.search = s

    st.markdown("<hr>", unsafe_allow_html=True)
    rc1, rc2 = st.columns([2, 5])
    with rc1:
        run = st.button("Run AI Scoring", use_container_width=True)
    with rc2:
        st.markdown(f'<div style="font-size:13px;color:#8b93a7;padding-top:9px;">Scores and ranks all <b style="color:#fff">{len(df):,}</b> candidates by match quality.</div>', unsafe_allow_html=True)

    if run:
        res = score_all(df, s, full_config())
        st.session_state.scored = res
        avg = sum(c["overall"] for c in res) / len(res) if res else 0
        st.session_state.runs.insert(0, {"time": datetime.now().strftime("%H:%M:%S"), "keywords": s["keywords"], "count": len(res), "avg": f"{avg:.1f}"})
        log("scored", f'{len(res)} candidates · "{s["keywords"]}"', "success")
        if len(res) < len(df):
            st.warning(f"Scored {len(res)} of {len(df)} — the rest were cut by 'Max candidates to score' (currently {s.get('max_results')}). Raise that slider to include everyone.")
        st.session_state.page = "AI Scoring"
        st.rerun()
