import streamlit as st
from core.ui import page_header, empty_state
STAGES = ["New","Reviewed","Contacted","Interviewing","Hired","Rejected"]
def render():
    page_header("gitbranch", "Candidate Pipeline", "Track shortlisted candidates through your hiring stages.")
    scored = st.session_state.scored
    if not scored:
        empty_state("gitbranch", "Pipeline is empty", "Run AI scoring first."); return
    pool = [c for c in scored if c["overall"] >= 70] or scored[:10]
    pipe = st.session_state.pipeline
    cols = st.columns(len(STAGES))
    for col, stage in zip(cols, STAGES):
        members = [c for c in pool if pipe.get(c["name"], "New") == stage]
        with col:
            st.markdown(f'<div class="pipe-col"><div class="pipe-h">{stage}</div><div style="font-size:18px;font-weight:700;color:#fff;margin:2px 0 8px;">{len(members)}</div>', unsafe_allow_html=True)
            for c in members[:6]:
                st.markdown(f'<div class="pipe-c"><div style="font-size:12px;font-weight:600;color:#fff;">{c["name"]}</div><div style="font-size:11px;color:#8b93a7;">{c["overall"]:.0f}/100 · {c["row"].get("country","")}</div></div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown('<div style="font-size:14px;font-weight:700;color:#fff;margin-bottom:6px;">Move a candidate</div>', unsafe_allow_html=True)
    nm = {c["name"]: c["name"] for c in pool}
    c1,c2,c3 = st.columns([3,3,1])
    with c1: who = st.selectbox("Candidate", list(nm.keys()))
    with c2: to = st.selectbox("Stage", STAGES)
    with c3:
        st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
        if st.button("Move"):
            st.session_state.pipeline[who] = to; st.rerun()
