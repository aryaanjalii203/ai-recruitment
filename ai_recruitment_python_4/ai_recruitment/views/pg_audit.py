import streamlit as st
from core.ui import page_header, empty_state
def render():
    page_header("logs", "Audit Logs", "Every action taken this session, for transparency.")
    logs = st.session_state.logs
    if not logs:
        empty_state("logs","No activity yet","Actions you take will be logged here."); return
    c1,c2=st.columns([3,1])
    with c2:
        if st.button("Clear logs", use_container_width=True):
            st.session_state.logs=[]; st.rerun()
    for lg in logs:
        cls={"success":"log-success","warning":"log-warning"}.get(lg["level"],"log-info")
        st.markdown(f'<div class="log {cls}"><span style="opacity:0.6">[{lg["time"]}]</span> <b>{lg["action"]}</b> {lg["detail"]}</div>', unsafe_allow_html=True)
