import streamlit as st
from core.ui import page_header, score_badge, empty_state
from core.icons import icon
from core.llm import outreach_draft, gmail_compose_url, mailto_url
from core.state import log


def render():
    page_header("mail", "Outreach", "Draft personalised messages for your top 10. Open them pre-filled in Gmail — you review and send.")
    scored = st.session_state.scored
    if not scored:
        empty_state("mail", "No candidates to contact yet", "Run AI scoring first."); return

    # Outreach pool = top 10 candidates
    pool = scored[:10]
    names = {c["name"]: f'{c["name"]} · {c["overall"]:.0f}/100' for c in pool}

    # Allow deep-link from Shortlist
    default_idx = 0
    target = st.session_state.get("outreach_target")
    if target and target in names:
        default_idx = list(names.keys()).index(target)

    sel = st.selectbox("Select candidate (top 10)", list(names.keys()), index=default_idx, format_func=lambda x: names[x])
    cs = next(c for c in scored if c["name"] == sel)
    r = cs["row"]
    email = str(r.get("_email", "") or "").strip()

    # Candidate header card
    email_chip = (
        f'<span class="ai-on">{icon("mail",size=12,color="#4ade80")} {email}</span>'
        if email else
        f'<span class="ai-off">{icon("mail",size=12,color="#8b93a7")} No email in CSV — add an "email" column to enable direct send</span>'
    )
    st.markdown(f"""
        <div class="card">
            <div style="display:flex;align-items:center;gap:12px;">
                <div>{score_badge(cs["overall"])}</div>
                <div style="flex:1">
                    <div style="font-weight:600;color:#fff;font-size:15px;">{cs["name"]}</div>
                    <div style="font-size:12px;color:#8b93a7;">{r.get("profile_title","")} · {r.get("country","")} · ${r.get("hourly_rate","")}/hr</div>
                </div>
            </div>
            <div style="margin-top:10px;">{email_chip}</div>
        </div>
    """, unsafe_allow_html=True)

    sender = st.text_input("Your name / sign-off", value=st.session_state.get("sender_name", "the hiring team"))
    st.session_state.sender_name = sender

    key = f"draft_{sel}"
    if key not in st.session_state:
        st.session_state[key] = outreach_draft(cs, st.session_state.search, sender)

    cgen, _ = st.columns([1, 4])
    with cgen:
        if st.button("Regenerate"):
            st.session_state[key] = outreach_draft(cs, st.session_state.search, sender)
            st.rerun()

    draft = st.text_area("Message (editable)", value=st.session_state[key], height=240, key=f"ta_{sel}")
    st.session_state[key] = draft

    subject = f"Opportunity for {cs['name']}"
    gmail = gmail_compose_url(email, subject, draft)
    mailto = mailto_url(email, subject, draft)

    a1, a2, a3 = st.columns(3)
    with a1:
        st.markdown(f'<a class="link" href="{gmail}" target="_blank" style="width:100%;justify-content:center;padding:10px;">{icon("mail",size=14,color="#3B82F6")} Open in Gmail</a>', unsafe_allow_html=True)
    with a2:
        st.markdown(f'<a class="link" href="{mailto}" style="width:100%;justify-content:center;padding:10px;">{icon("mail",size=14,color="#3B82F6")} Open in Mail app</a>', unsafe_allow_html=True)
    with a3:
        if st.button("Mark as drafted", use_container_width=True):
            st.session_state.drafts[sel] = draft
            log("outreach_drafted", cs["name"], "success")
            st.success("Saved.")

    st.markdown('<div style="font-size:12px;color:#8b93a7;margin-top:14px;">The app never sends email itself — it opens a pre-filled Gmail compose window so you stay in control of every message. If the CSV includes an <b>email</b> column, the recipient is filled automatically.</div>', unsafe_allow_html=True)

    # ── Quick outreach for all top 10 ──
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown('<div style="font-size:15px;font-weight:700;color:#fff;margin-bottom:8px;">Quick Outreach — All Top 10</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-size:12px;color:#8b93a7;margin-bottom:10px;">A ready Gmail link for every shortlisted candidate. Each uses a personalised template.</div>', unsafe_allow_html=True)

    for c in pool:
        rc = c["row"]
        em = str(rc.get("_email", "") or "").strip()
        body = outreach_draft(c, st.session_state.search, sender)
        g = gmail_compose_url(em, f"Opportunity for {c['name']}", body)
        em_label = em if em else "no email — Gmail opens blank recipient"
        st.markdown(f"""
            <div class="row" style="grid-template-columns:56px 1fr 150px 130px;">
                <div>{score_badge(c['overall'])}</div>
                <div><div class="r-name">{c['name']}</div><div class="r-title">{rc.get('profile_title','')[:42]}</div></div>
                <div class="r-col" style="text-align:left;font-size:11.5px;">{em_label}</div>
                <div style="text-align:right;"><a class="link" href="{g}" target="_blank" style="padding:5px 10px;">{icon("mail",size=12,color="#3B82F6")} Gmail</a></div>
            </div>
        """, unsafe_allow_html=True)
