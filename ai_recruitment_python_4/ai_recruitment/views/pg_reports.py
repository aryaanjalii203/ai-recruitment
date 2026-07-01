import streamlit as st
from datetime import datetime
from core.ui import page_header, empty_state
from core.sample_data import rows_to_csv
from core.scoring import CANONICAL_COLUMNS


def render():
    page_header("filebar", "Reports", "Export candidate data and session summaries.")
    scored = st.session_state.scored
    if not scored:
        empty_state("filebar", "Nothing to report yet", "Run AI scoring first."); return

    strong = [c for c in scored if c["overall"] >= 70]
    mod = [c for c in scored if 45 <= c["overall"] < 70]
    weak = [c for c in scored if c["overall"] < 45]
    avg = sum(c["overall"] for c in scored) / len(scored)

    # summary card as a single block
    st.markdown(f"""
        <div class="card">
            <div style="display:grid;grid-template-columns:repeat(5,1fr);text-align:center;gap:12px;">
                <div><div style="font-size:24px;font-weight:800;color:#fff;">{len(scored)}</div><div style="font-size:12px;color:#5a6478;">Total Scored</div></div>
                <div><div style="font-size:24px;font-weight:800;color:#4ade80;">{len(strong)}</div><div style="font-size:12px;color:#5a6478;">Strong</div></div>
                <div><div style="font-size:24px;font-weight:800;color:#fbbf24;">{len(mod)}</div><div style="font-size:12px;color:#5a6478;">Moderate</div></div>
                <div><div style="font-size:24px;font-weight:800;color:#f87171;">{len(weak)}</div><div style="font-size:12px;color:#5a6478;">Weak</div></div>
                <div><div style="font-size:24px;font-weight:800;color:#6366f1;">{avg:.0f}</div><div style="font-size:12px;color:#5a6478;">Avg Score</div></div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Full ranked preview table (all candidates)
    st.markdown('<div style="font-size:15px;font-weight:700;color:#fff;margin:8px 0;">All Candidates (ranked)</div>', unsafe_allow_html=True)
    import pandas as pd
    table = pd.DataFrame([{
        "Rank": c["rank"], "Name": c["name"], "Score": round(c["overall"], 1),
        "Title": c["row"].get("profile_title", ""), "Country": c["row"].get("country", ""),
        "Rate": c["row"].get("hourly_rate", ""), "JSS": c["row"].get("job_success_score", ""),
        "Complete%": c["completeness"],
    } for c in scored])
    st.dataframe(table, use_container_width=True, height=360, hide_index=True)

    # Build export data
    ranked_cols = ["rank", "name", "overall", "completeness"] + [c for c in CANONICAL_COLUMNS if c != "name"]
    ranked_rows = []
    for c in scored:
        d = {"rank": c["rank"], "name": c["name"], "overall": c["overall"], "completeness": c["completeness"]}
        d.update({k: c["row"].get(k, "") for k in CANONICAL_COLUMNS if k != "name"})
        ranked_rows.append(d)

    st.markdown('<div style="font-size:15px;font-weight:700;color:#fff;margin:14px 0 8px;">Export</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.download_button("All ranked (CSV)", data=rows_to_csv(ranked_rows, ranked_cols), file_name="ranked_candidates.csv", mime="text/csv", use_container_width=True)
    with c2:
        st.download_button("Strong only (CSV)", data=rows_to_csv([c["row"] for c in strong], CANONICAL_COLUMNS), file_name="strong_candidates.csv", mime="text/csv", use_container_width=True)
    with c3:
        st.download_button("Session report (TXT)", data=_text_report(scored, st.session_state.search), file_name="session_report.txt", mime="text/plain", use_container_width=True)


def _text_report(scored, search):
    L = ["=" * 56, "AI RECRUITMENT — SESSION REPORT", f"Generated: {datetime.now():%Y-%m-%d %H:%M}", "=" * 56, "",
         f"Keywords: {search.get('keywords')}", f"Countries: {search.get('target_countries')}",
         f"Rate band: ${search.get('min_rate')}-${search.get('max_rate')}/hr", f"Total scored: {len(scored)}", "", "-" * 56, "TOP 15 CANDIDATES", "-" * 56]
    for c in scored[:15]:
        L.append(f"\n#{c['rank']} {c['name']} — {c['overall']:.0f}/100")
        L.append(f"   {c['row'].get('profile_title','')}")
        L.append(f"   {c['row'].get('country','')} · ${c['row'].get('hourly_rate','')}/hr · JSS {c['row'].get('job_success_score','')}%")
    L += ["", "=" * 56, "All hiring decisions remain under human control.", "=" * 56]
    return "\n".join(L)
