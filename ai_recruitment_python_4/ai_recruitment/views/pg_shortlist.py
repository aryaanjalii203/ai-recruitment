import streamlit as st
from core.ui import page_header, score_ring, score_badge, empty_state
from core.scoring import tier
from core.icons import icon
from core.state import log


def render():
    page_header("star", "Shortlist", "Your top 10 strongest matches, ready for outreach.")
    scored = st.session_state.scored
    if not scored:
        empty_state("star", "Nothing to shortlist yet", "Upload a CSV and run AI scoring first."); return

    top10 = scored[:10]
    strong = [c for c in scored if c["overall"] >= 70]

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Scored", len(scored))
    m2.metric("Strong Matches", len(strong))
    m3.metric("Best Match", f'{scored[0]["overall"]:.0f}')
    st.markdown("")

    st.markdown('<div style="font-size:15px;font-weight:700;color:#fff;margin-bottom:8px;">Top 10 Candidates</div>', unsafe_allow_html=True)
    st.markdown("""
        <div style="display:grid;grid-template-columns:40px 56px 1fr 90px 60px 70px 120px;gap:10px;padding:5px 14px;font-size:10.5px;color:#5a6478;text-transform:uppercase;letter-spacing:0.5px;">
            <div style="text-align:center">#</div><div>Score</div><div>Candidate</div><div style="text-align:right">Country</div>
            <div style="text-align:right">JSS</div><div style="text-align:right">Rate</div><div style="text-align:right">Match</div>
        </div>
    """, unsafe_allow_html=True)

    for c in top10:
        r = c["row"]
        warn = ' &#9888;' if c["incomplete"] else ''
        col_row, col_btn = st.columns([16, 1])
        with col_row:
            st.markdown(f"""
                <div class="row" style="grid-template-columns:40px 56px 1fr 90px 60px 70px 120px;">
                    <div class="r-rank">{c['rank']}</div>
                    <div>{score_ring(c['overall'])}</div>
                    <div><div class="r-name">{c['name']}{warn}</div><div class="r-title">{r.get('profile_title','')[:46]}</div></div>
                    <div class="r-col">{r.get('country','')}</div>
                    <div class="r-col">{r.get('job_success_score','')}%</div>
                    <div class="r-col">${r.get('hourly_rate','')}/hr</div>
                    <div style="text-align:right">{score_badge(c['overall'])}</div>
                </div>
            """, unsafe_allow_html=True)
        with col_btn:
            if st.button("Mail", key=f"sl_out_{c['name']}", help="Draft outreach for this candidate"):
                st.session_state.outreach_target = c["name"]
                st.session_state.page = "Outreach"
                st.rerun()

    st.markdown('<div style="font-size:12.5px;color:#8b93a7;margin-top:14px;">Click <b>Mail</b> on any candidate to open a ready-to-send outreach message.</div>', unsafe_allow_html=True)
