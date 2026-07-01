import streamlit as st
from core.ui import page_header, empty_state


def render():
    page_header("analytics", "Analytics", "Insights across all scored candidates.")
    scored = st.session_state.scored
    if not scored:
        empty_state("analytics", "No data yet", "Run AI scoring first."); return

    total = len(scored)
    strong = len([c for c in scored if c["overall"] >= 70])
    mod = len([c for c in scored if 45 <= c["overall"] < 70])
    weak = total - strong - mod
    avg = sum(c["overall"] for c in scored) / total

    def _rate(c):
        try: return float(c["row"].get("hourly_rate", 0) or 0)
        except: return 0.0
    avg_rate = sum(_rate(c) for c in scored) / total

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total", total)
    m2.metric("Strong", strong)
    m3.metric("Avg Score", f"{avg:.1f}")
    m4.metric("Avg Rate", f"${avg_rate:.0f}/hr")
    st.markdown("")

    c1, c2 = st.columns(2)

    # ── Score distribution (whole card as one HTML block) ──
    with c1:
        bins = {"0–24": 0, "25–44": 0, "45–69": 0, "70–89": 0, "90–100": 0}
        for c in scored:
            s = c["overall"]
            k = "0–24" if s < 25 else "25–44" if s < 45 else "45–69" if s < 70 else "70–89" if s < 90 else "90–100"
            bins[k] += 1
        mx = max(bins.values()) or 1
        bars = ""
        for k, v in bins.items():
            clr = "#22C55E" if k in ("70–89", "90–100") else "#F59E0B" if k == "45–69" else "#EF4444"
            w = v / mx * 100
            bars += (
                f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">'
                f'<div style="width:60px;font-size:12px;color:#8b93a7">{k}</div>'
                f'<div style="flex:1;background:#0d1428;border-radius:4px;height:18px;">'
                f'<div style="width:{w:.0f}%;height:18px;border-radius:4px;background:{clr};"></div></div>'
                f'<div style="width:28px;text-align:right;font-size:12px;color:#fff;">{v}</div></div>'
            )
        st.markdown(
            f'<div class="card"><div style="font-weight:600;color:#fff;margin-bottom:14px;">Score Distribution</div>{bars}</div>',
            unsafe_allow_html=True,
        )

    # ── Candidates by country ──
    with c2:
        cc = {}
        for c in scored:
            k = c["row"].get("country", "Unknown") or "Unknown"
            cc[k] = cc.get(k, 0) + 1
        top = sorted(cc.items(), key=lambda x: x[1], reverse=True)[:10]
        mx = top[0][1] if top else 1
        bars = ""
        for k, v in top:
            w = v / mx * 100
            bars += (
                f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">'
                f'<div style="width:96px;font-size:12px;color:#8b93a7;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{k}</div>'
                f'<div style="flex:1;background:#0d1428;border-radius:4px;height:18px;">'
                f'<div style="width:{w:.0f}%;height:18px;border-radius:4px;background:linear-gradient(90deg,#3B82F6,#6366f1);"></div></div>'
                f'<div style="width:28px;text-align:right;font-size:12px;color:#fff;">{v}</div></div>'
            )
        st.markdown(
            f'<div class="card"><div style="font-weight:600;color:#fff;margin-bottom:14px;">Candidates by Country</div>{bars}</div>',
            unsafe_allow_html=True,
        )

    # ── Average score by country + rate distribution ──
    c3, c4 = st.columns(2)
    with c3:
        cs = {}
        for c in scored:
            k = c["row"].get("country", "Unknown") or "Unknown"
            cs.setdefault(k, []).append(c["overall"])
        avgc = sorted(((k, sum(v)/len(v)) for k, v in cs.items()), key=lambda x: x[1], reverse=True)[:8]
        mx = avgc[0][1] if avgc else 1
        bars = ""
        for k, v in avgc:
            w = v / 100 * 100
            clr = "#22C55E" if v >= 70 else "#F59E0B" if v >= 45 else "#EF4444"
            bars += (
                f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">'
                f'<div style="width:96px;font-size:12px;color:#8b93a7;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{k}</div>'
                f'<div style="flex:1;background:#0d1428;border-radius:4px;height:18px;">'
                f'<div style="width:{w:.0f}%;height:18px;border-radius:4px;background:{clr};"></div></div>'
                f'<div style="width:34px;text-align:right;font-size:12px;color:#fff;">{v:.0f}</div></div>'
            )
        st.markdown(
            f'<div class="card"><div style="font-weight:600;color:#fff;margin-bottom:14px;">Avg Score by Country</div>{bars}</div>',
            unsafe_allow_html=True,
        )
    with c4:
        rbins = {"$0–14": 0, "$15–24": 0, "$25–39": 0, "$40–59": 0, "$60+": 0}
        for c in scored:
            r = _rate(c)
            k = "$0–14" if r < 15 else "$15–24" if r < 25 else "$25–39" if r < 40 else "$40–59" if r < 60 else "$60+"
            rbins[k] += 1
        mx = max(rbins.values()) or 1
        bars = ""
        for k, v in rbins.items():
            w = v / mx * 100
            bars += (
                f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">'
                f'<div style="width:70px;font-size:12px;color:#8b93a7">{k}</div>'
                f'<div style="flex:1;background:#0d1428;border-radius:4px;height:18px;">'
                f'<div style="width:{w:.0f}%;height:18px;border-radius:4px;background:linear-gradient(90deg,#6366f1,#8b5cf6);"></div></div>'
                f'<div style="width:28px;text-align:right;font-size:12px;color:#fff;">{v}</div></div>'
            )
        st.markdown(
            f'<div class="card"><div style="font-weight:600;color:#fff;margin-bottom:14px;">Hourly Rate Distribution</div>{bars}</div>',
            unsafe_allow_html=True,
        )

    # ── Scoring runs ──
    runs = st.session_state.runs[:8]
    runs_html = '<div class="card"><div style="font-weight:600;color:#fff;margin-bottom:12px;">Scoring Runs</div>'
    if runs:
        for r in runs:
            runs_html += (
                f'<div style="display:flex;justify-content:space-between;font-size:12.5px;padding:8px 12px;background:#0d1428;border:1px solid #1f2940;border-radius:8px;margin-bottom:5px;">'
                f'<span style="color:#cbd3e6">{r["keywords"]}</span>'
                f'<span style="color:#8b93a7">{r["count"]} candidates · avg {r["avg"]} · {r["time"]}</span></div>'
            )
    else:
        runs_html += '<div style="font-size:12px;color:#5a6478;">No runs yet.</div>'
    runs_html += '</div>'
    st.markdown(runs_html, unsafe_allow_html=True)
