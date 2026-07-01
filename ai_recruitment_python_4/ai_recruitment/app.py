import streamlit as st
from core.theme import apply_theme
from core.state import init_state
from core.icons import icon
from core.llm import check_ollama

st.set_page_config(page_title="AI Recruitment Automation", page_icon="🤖", layout="wide", initial_sidebar_state="expanded")
apply_theme()
init_state()

if st.session_state.llm_status is None:
    st.session_state.llm_status = check_ollama()

from views import (
    pg_dashboard, pg_upload, pg_scoring, pg_shortlist, pg_outreach,
    pg_pipeline, pg_analytics, pg_reports, pg_team, pg_settings, pg_audit,
)

NAV = {
    "": [("Dashboard", "dashboard", pg_dashboard)],
    "RECRUITMENT": [
        ("Upload Candidates", "upload", pg_upload),
        ("AI Scoring", "sparkles", pg_scoring),
        ("Shortlist", "star", pg_shortlist),
        ("Outreach", "mail", pg_outreach),
        ("Candidate Pipeline", "gitbranch", pg_pipeline),
    ],
    "ANALYTICS": [
        ("Analytics", "analytics", pg_analytics),
        ("Reports", "filebar", pg_reports),
    ],
    "MANAGEMENT": [
        ("Team Members", "team", pg_team),
        ("Settings", "settings", pg_settings),
        ("Audit Logs", "logs", pg_audit),
    ],
}
PAGES = {}
for items in NAV.values():
    for label, ic, mod in items:
        PAGES[label] = mod

with st.sidebar:
    st.markdown(f"""
        <div class="brand">
            <div class="brand-logo">{icon("robot", size=22, color="#fff")}</div>
            <div><div class="brand-name">AI Recruitment</div><div class="brand-sub">Automation</div></div>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("<div class='side-div'></div>", unsafe_allow_html=True)

    for section, items in NAV.items():
        if section:
            st.markdown(f'<div class="sec-label">{section}</div>', unsafe_allow_html=True)
        for label, ic, mod in items:
            active = st.session_state.page == label
            ci, cb = st.columns([1, 6], gap="small")
            with ci:
                clr = "#fff" if active else "#8b93a7"
                st.markdown(f'<div class="nav-ic {"nav-ic-active" if active else ""}">{icon(ic, size=18, color=clr)}</div>', unsafe_allow_html=True)
            with cb:
                if st.button(label, key=f"nav_{label}", use_container_width=True):
                    st.session_state.page = label
                    st.rerun()

    st.markdown("<div class='side-div'></div>", unsafe_allow_html=True)
    st.markdown(f"""
        <div class="plan">
            <div class="plan-h">{icon("crown", size=14, color="#F59E0B")} Plan: Self-hosted</div>
            <div class="plan-d">Open-source, runs entirely on your machine. No subscription.</div>
        </div>
        <div class="uf">
            <div class="uf-av">R</div>
            <div style="flex:1"><div class="uf-n">Recruiter</div><div class="uf-r">Admin</div></div>
        </div>
    """, unsafe_allow_html=True)

PAGES[st.session_state.page].render()
