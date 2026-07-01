import streamlit as st
from core.icons import icon, header_icon
from core.ui import score_badge, workflow_stepper, empty_state
from core.sample_data import template_csv, SAMPLE_ROWS
from core.scoring import score_all, tier
from core.state import full_config, log


def render():
    scored = st.session_state.scored
    total = len(scored)
    strong = len([c for c in scored if c["overall"] >= 70])
    mod = len([c for c in scored if 45 <= c["overall"] < 70])
    weak = len([c for c in scored if c["overall"] < 45])
    avg = f'{sum(c["overall"] for c in scored)/total:.1f}' if total else "—"

    # Hero
    c1, c2 = st.columns([3, 2])
    with c1:
        st.markdown("""
            <div class="hero-title">AI Recruitment Dashboard</div>
            <div class="hero-sub">Find, score and hire top talent faster with AI.</div>
        """, unsafe_allow_html=True)
    with c2:
        b1, b2 = st.columns(2)
        with b1:
            st.download_button("View Sample CSV", data=template_csv(), file_name="candidate_template.csv", mime="text/csv", use_container_width=True)
        with b2:
            if st.button("Upload Candidates", use_container_width=True):
                st.session_state.page = "Upload Candidates"; st.rerun()

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # Get started + how it works
    g1, g2 = st.columns([2, 3])
    with g1:
        st.markdown("""
            <div class="card" style="height:100%;">
                <div style="color:#fff;font-weight:600;font-size:16px;margin-bottom:4px;">Get started in seconds</div>
                <p style="font-size:13px;color:#8b93a7;margin-bottom:14px;">Upload a candidate CSV exported from your talent search, then let AI score and rank everyone.</p>
            </div>
        """, unsafe_allow_html=True)
        gb1, gb2 = st.columns(2)
        with gb1:
            if st.button("Upload CSV", key="dash_up", use_container_width=True):
                st.session_state.page = "Upload Candidates"; st.rerun()
        with gb2:
            if st.button("Load sample data", key="dash_sample", use_container_width=True):
                _load_sample()
                st.rerun()
    with g2:
        st.markdown('<div class="card"><div style="color:#fff;font-weight:600;font-size:15px;margin-bottom:14px;">How it works</div>', unsafe_allow_html=True)
        workflow_stepper()
        st.markdown("</div>", unsafe_allow_html=True)

    # Stat cards
    specs = [
        ("users", "blue", "#3B82F6", "rgba(59,130,246,0.13)", "Total Candidates", total, "Scored this session" if total else "No candidates yet"),
        ("check", "green", "#22C55E", "rgba(34,197,94,0.13)", "Strong Matches", strong, "Score 70 and above"),
        ("trending", "amber", "#F59E0B", "rgba(245,158,11,0.13)", "Moderate Matches", mod, "Score 45 – 69"),
        ("target", "red", "#EF4444", "rgba(239,68,68,0.13)", "Weak Matches", weak, "Score below 45"),
        ("gauge", "violet", "#6366f1", "rgba(99,102,241,0.13)", "Average Score", avg, "Across all candidates" if total else "N/A"),
    ]
    for col, (ic, tone, fg, bg, label, val, note) in zip(st.columns(5), specs):
        col.markdown(f"""
            <div class="stat-card">
                <div class="stat-ic" style="background:{bg};">{icon(ic, size=18, color=fg)}</div>
                <div class="stat-v">{val}</div>
                <div class="stat-l">{label}</div>
                <div class="stat-n">{note}</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

    # Table + distribution
    t1, t2 = st.columns([3, 2])
    with t1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        head = st.columns([1, 1])
        with head[0]:
            st.markdown('<div style="color:#fff;font-weight:600;font-size:15px;">Top Candidates</div>', unsafe_allow_html=True)
        with head[1]:
            if total:
                if st.button("View all →", key="dash_viewall"):
                    st.session_state.page = "AI Scoring"; st.rerun()

        if total == 0:
            empty_state("users", "No candidates yet", "Upload a CSV or load sample data to see ranked candidates.")
        else:
            st.markdown("""
                <div style="display:grid;grid-template-columns:36px 1fr 90px 60px 70px 120px;gap:8px;padding:6px 4px;font-size:10.5px;color:#5a6478;text-transform:uppercase;letter-spacing:0.5px;border-bottom:1px solid #1f2940;">
                    <div>#</div><div>Candidate</div><div>Country</div><div>JSS</div><div>Rate</div><div style="text-align:right">Score</div>
                </div>
            """, unsafe_allow_html=True)
            for c in scored[:6]:
                r = c["row"]
                warn = ' ⚠' if c["incomplete"] else ''
                st.markdown(f"""
                    <div style="display:grid;grid-template-columns:36px 1fr 90px 60px 70px 120px;gap:8px;padding:10px 4px;border-bottom:1px solid rgba(31,41,64,0.5);align-items:center;">
                        <div style="color:#5a6478;font-size:13px;">{c['rank']}</div>
                        <div><div class="r-name">{c['name']}{warn}</div><div class="r-title">{r.get('profile_title','')[:42]}</div></div>
                        <div class="r-col" style="text-align:left">{r.get('country','')}</div>
                        <div class="r-col" style="text-align:left">{r.get('job_success_score','')}%</div>
                        <div class="r-col" style="text-align:left">${r.get('hourly_rate','')}/hr</div>
                        <div style="text-align:right">{score_badge(c['overall'])}</div>
                    </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with t2:
        st.markdown('<div class="card"><div style="color:#fff;font-weight:600;font-size:15px;margin-bottom:12px;">Match Distribution</div>', unsafe_allow_html=True)
        if total:
            seg = [("Strong", strong, "#22C55E"), ("Moderate", mod, "#F59E0B"), ("Weak", weak, "#EF4444")]
            mx = max(strong, mod, weak, 1)
            for name, val, clr in seg:
                w = val / mx * 100
                st.markdown(f"""
                    <div style="margin-bottom:10px;">
                        <div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:4px;"><span style="color:#8b93a7">{name}</span><span style="color:#fff;font-weight:600">{val}</span></div>
                        <div style="background:#0d1428;border-radius:4px;height:8px;"><div style="width:{w:.0f}%;height:8px;border-radius:4px;background:{clr};"></div></div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div style="font-size:12.5px;color:#5a6478;">No data yet.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Recent activity
        st.markdown('<div class="card"><div style="color:#fff;font-weight:600;font-size:15px;margin-bottom:10px;">Recent Activity</div>', unsafe_allow_html=True)
        logs = st.session_state.logs[:5]
        if logs:
            for lg in logs:
                clr = {"success": "#4ade80", "warning": "#fbbf24"}.get(lg["level"], "#8b93a7")
                st.markdown(f'<div style="font-size:12px;padding:4px 0;border-bottom:1px solid rgba(31,41,64,0.4);"><span style="color:#5a6478">[{lg["time"]}]</span> <span style="color:{clr}">{lg["action"]}</span> <span style="color:#8b93a7">{lg["detail"]}</span></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="font-size:12.5px;color:#5a6478;">No activity yet.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)


def _load_sample():
    st.session_state.df = [dict(r) for r in SAMPLE_ROWS]
    res = score_all(st.session_state.df, st.session_state.search, full_config())
    st.session_state.scored = res
    avg = sum(c["overall"] for c in res) / len(res) if res else 0
    from datetime import datetime
    st.session_state.runs.insert(0, {"time": datetime.now().strftime("%H:%M:%S"), "keywords": st.session_state.search["keywords"], "count": len(res), "avg": f"{avg:.1f}"})
    log("sample_loaded", f"{len(SAMPLE_ROWS)} demo candidates scored", "success")
