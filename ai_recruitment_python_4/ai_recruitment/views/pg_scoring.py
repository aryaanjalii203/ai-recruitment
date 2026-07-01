import streamlit as st
from core.ui import page_header, score_ring, score_badge, empty_state
from core.icons import icon
from core.scoring import tier
from core.llm import candidate_summary
from core.state import log


def render():
    page_header("sparkles", "AI Scoring", "Every candidate scored, ranked, and explained. Click a row for the full breakdown.")

    scored = st.session_state.scored
    if not scored:
        empty_state("sparkles", "Nothing scored yet", "Upload candidates and run AI scoring, or load sample data from the Dashboard.")
        if st.button("Go to Upload"):
            st.session_state.page = "Upload Candidates"; st.rerun()
        return

    # Guard against stale results: if the uploaded data has more rows than what's scored,
    # the user likely uploaded a new CSV without re-running scoring.
    df = st.session_state.get("df") or []
    if df and len(df) != len(scored):
        st.warning(
            f"Your uploaded file has **{len(df)} candidates**, but these results were scored from "
            f"**{len(scored)}**. Re-run scoring to update."
        )
        if st.button("Re-run AI Scoring on current file"):
            from core.scoring import score_all
            from core.state import full_config, log
            from datetime import datetime
            res = score_all(df, st.session_state.search, full_config())
            st.session_state.scored = res
            avg = sum(c["overall"] for c in res) / len(res) if res else 0
            st.session_state.runs.insert(0, {"time": datetime.now().strftime("%H:%M:%S"), "keywords": st.session_state.search["keywords"], "count": len(res), "avg": f"{avg:.1f}"})
            log("scored", f"{len(res)} candidates (re-run)", "success")
            st.rerun()

    total = len(scored)
    strong = len([c for c in scored if c["overall"] >= 70])
    avg = sum(c["overall"] for c in scored) / total

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Candidates", total)
    m2.metric("Strong (70+)", strong)
    m3.metric("Avg Score", f"{avg:.1f}")
    m4.metric("Top Score", f'{scored[0]["overall"]:.0f}')
    st.markdown("")

    # Filters
    f1, f2, f3 = st.columns([2, 2, 3])
    with f1:
        min_s = st.slider("Min score", 0, 100, 0)
    with f2:
        show = st.selectbox("Show", ["All", "Strong (70+)", "Moderate (45–69)", "Weak (<45)"])
    with f3:
        q = st.text_input("Search by name or title", placeholder="filter…")

    filt = [c for c in scored if c["overall"] >= min_s]
    if show.startswith("Strong"): filt = [c for c in filt if c["overall"] >= 70]
    elif show.startswith("Moderate"): filt = [c for c in filt if 45 <= c["overall"] < 70]
    elif show.startswith("Weak"): filt = [c for c in filt if c["overall"] < 45]
    if q:
        ql = q.lower()
        filt = [c for c in filt if ql in c["name"].lower() or ql in str(c["row"].get("profile_title", "")).lower()]

    head_l, head_r = st.columns([3, 2])
    with head_l:
        st.markdown(f'<div style="font-size:12px;color:#5a6478;margin:8px 0;">{len(filt)} of {total} candidates</div>', unsafe_allow_html=True)
    with head_r:
        view_mode = st.radio("View", ["Cards (detailed)", "Table (all at once)"], horizontal=True, label_visibility="collapsed")

    if not filt:
        st.info("No candidates match these filters.")
        return

    # ── TABLE VIEW: every candidate, fast & sortable ──
    if view_mode.startswith("Table"):
        import pandas as pd
        df = pd.DataFrame([{
            "#": c["rank"],
            "Score": round(c["overall"], 1),
            "Match": "Strong" if c["overall"] >= 70 else "Moderate" if c["overall"] >= 45 else "Weak",
            "Name": c["name"],
            "Title": c["row"].get("profile_title", ""),
            "Country": c["row"].get("country", ""),
            "Rate": f'${c["row"].get("hourly_rate","")}/hr',
            "JSS": f'{c["row"].get("job_success_score","")}%',
            "Earnings": f'${c["row"].get("total_earnings","")}',
            "Hours": c["row"].get("hours_worked", ""),
            "English": c["row"].get("english_level", ""),
            "Complete%": c["completeness"],
        } for c in filt])
        st.dataframe(df, use_container_width=True, height=460, hide_index=True)

        # let user open one candidate's breakdown
        names = [c["name"] for c in filt]
        pick = st.selectbox("Open full breakdown for", ["—"] + names)
        if pick != "—":
            st.session_state.focus_candidate = pick
        st.markdown('<div style="font-size:12px;color:#8b93a7;margin-top:6px;">Tip: click any column header to sort. Use the filters above to narrow the list.</div>', unsafe_allow_html=True)

    # ── CARD VIEW: detailed rows (cap render for very large lists) ──
    else:
        st.markdown("""
            <div style="display:grid;grid-template-columns:40px 56px 1fr 90px 60px 70px 120px;gap:10px;padding:5px 14px;font-size:10.5px;color:#5a6478;text-transform:uppercase;letter-spacing:0.5px;">
                <div style="text-align:center">#</div><div>Score</div><div>Candidate</div><div style="text-align:right">Country</div>
                <div style="text-align:right">JSS</div><div style="text-align:right">Rate</div><div style="text-align:right">Match</div>
            </div>
        """, unsafe_allow_html=True)

        RENDER_CAP = 60
        for c in filt[:RENDER_CAP]:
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
                if st.button("View", key=f"open_{c['name']}", help="View breakdown"):
                    st.session_state.focus_candidate = c["name"]
                    st.rerun()
        if len(filt) > RENDER_CAP:
            st.info(f"Showing first {RENDER_CAP} as cards. Switch to **Table (all at once)** above to see all {len(filt)} candidates.")

    # Detail
    focus = st.session_state.focus_candidate
    if focus:
        match = next((c for c in scored if c["name"] == focus), None)
        if match:
            _detail(match)


def _detail(c):
    r = c["row"]
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:4px;">{score_ring(c["overall"])}<div><div style="font-size:18px;font-weight:700;color:#fff;">{c["name"]}</div><div style="font-size:13px;color:#8b93a7;">{r.get("profile_title","")}</div></div></div>', unsafe_allow_html=True)

    d1, d2, d3, d4, d5 = st.columns(5)
    d1.metric("Overall", f'{c["overall"]:.0f}')
    d2.metric("Completeness", f'{c["completeness"]:.0f}%')
    d3.metric("JSS", f'{r.get("job_success_score","")}%')
    d4.metric("Rate", f'${r.get("hourly_rate","")}/hr')
    d5.metric("Country", r.get("country", ""))

    tab1, tab2, tab3 = st.tabs(["Score Breakdown", "Profile", "AI Summary"])
    with tab1:
        st.markdown(f'<div style="font-size:12px;color:#8b93a7;margin-bottom:10px;">Base score {c["base"]:.1f} → after completeness adjustment: <b style="color:#fff">{c["overall"]:.1f}</b></div>', unsafe_allow_html=True)
        max_contrib = max((f["contribution"] for f in c["factors"]), default=1) or 1
        for f in c["factors"]:
            w = f["contribution"] / max_contrib * 100
            st.markdown(f"""
                <div class="fb-row">
                    <div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:3px;">
                        <span style="color:#cbd3e6">{f['label']}</span>
                        <span style="color:#8b93a7">+{f['contribution']:.1f} pts</span>
                    </div>
                    <div class="fb-bg"><div class="fb-fill" style="width:{w:.0f}%;"></div></div>
                    <div style="font-size:11px;color:#5a6478;margin-top:2px;">{f['note']}</div>
                </div>
            """, unsafe_allow_html=True)

    with tab2:
        skills = " ".join(f'<span class="tag">{s.strip()}</span>' for s in str(r.get("skills", "")).split(",") if s.strip())
        url = r.get("profile_url", "")
        st.markdown(f"""
            <div class="card">
                <div style="display:flex;flex-direction:column;gap:9px;">
                    {_kv("English", r.get("english_level",""))}
                    {_kv("Availability", r.get("availability",""))}
                    {_kv("Total earnings", f"${r.get('total_earnings','')}")}
                    {_kv("Hours worked", r.get("hours_worked",""))}
                    {_kv("Rating", f"{r.get('rating','')} ({r.get('reviews_count','')} reviews)")}
                    {_kv("Portfolio items", r.get("portfolio_items",""))}
                    {_kv("Talent type", r.get("talent_type",""))}
                </div>
                <div style="margin-top:12px;">{skills}</div>
                {f'<div style="margin-top:12px;"><a class="link" href="{url}" target="_blank">{icon("globe",size=13,color="#3B82F6")} View Upwork profile</a></div>' if url else ''}
            </div>
        """, unsafe_allow_html=True)
        if c["incomplete"]:
            st.markdown(f'<div style="font-size:12px;color:#fbbf24;">⚠ Profile {c["completeness"]:.0f}% complete — missing: {", ".join(c["missing"][:5])}</div>', unsafe_allow_html=True)

    with tab3:
        key = c["name"]
        if key not in st.session_state.summaries:
            if st.button("Generate AI summary", key=f"sum_{key}"):
                with st.spinner("Generating (uses local Ollama if available, else template)…"):
                    st.session_state.summaries[key] = candidate_summary(c, st.session_state.search)
                st.rerun()
            st.caption("Uses your local Ollama model if running, otherwise a clean template.")
        else:
            st.markdown(f'<div class="card"><div style="font-size:13.5px;color:#cbd3e6;line-height:1.7;">{st.session_state.summaries[key]}</div></div>', unsafe_allow_html=True)
            if st.button("Regenerate", key=f"resum_{key}"):
                del st.session_state.summaries[key]; st.rerun()

    if st.button("Close", key=f"close_{c['name']}"):
        st.session_state.focus_candidate = None; st.rerun()


def _kv(k, v):
    return f'<div style="display:flex;justify-content:space-between;border-bottom:1px solid #1f2940;padding-bottom:7px;"><span style="font-size:13px;color:#5a6478">{k}</span><span style="font-size:13px;color:#e6e9f0">{v}</span></div>'
