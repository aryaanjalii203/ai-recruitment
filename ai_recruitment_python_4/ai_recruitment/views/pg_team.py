import streamlit as st
from core.ui import page_header
def render():
    page_header("team", "Team Members", "Manage who has access to this workspace.")
    members = [("Recruiter","Admin · Owner","R","#22C55E"),("Anjali Kumari","Recruiter","A","#3B82F6"),("Hiring Manager","Reviewer","H","#F59E0B")]
    for name, role, ini, clr in members:
        st.markdown(f'<div class="card" style="display:flex;align-items:center;gap:14px;"><div style="width:40px;height:40px;border-radius:50%;background:{clr};display:flex;align-items:center;justify-content:center;font-weight:700;color:#fff;">{ini}</div><div style="flex:1;"><div style="font-size:14px;font-weight:600;color:#fff;">{name}</div><div style="font-size:12px;color:#8b93a7;">{role}</div></div></div>', unsafe_allow_html=True)
    st.caption("Multi-user access is part of the self-hosted roadmap.")
