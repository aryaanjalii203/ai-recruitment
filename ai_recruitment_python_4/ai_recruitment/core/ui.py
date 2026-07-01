"""ui.py — shared rendering helpers."""
import streamlit as st
from core.icons import header_icon, icon
from core.scoring import tier


def page_header(icon_name, title, sub):
    st.markdown(f"""
        <div class="ph">
            {header_icon(icon_name, size=24)}
            <div>
                <div class="ph-title">{title}</div>
                <div class="ph-sub">{sub}</div>
            </div>
        </div>
        <hr>
    """, unsafe_allow_html=True)


def score_badge(score):
    t = tier(score)
    cls = "sb-strong" if t == "strong" else "sb-mod" if t == "moderate" else "sb-weak"
    label = "Strong" if t == "strong" else "Moderate" if t == "moderate" else "Weak"
    return f'<span class="score-badge {cls}">{score:.0f} · {label}</span>'


def score_ring(score):
    t = tier(score)
    cls = "ring-s" if t == "strong" else "ring-m" if t == "moderate" else "ring-w"
    pct = max(0, min(100, score)) * 3.6
    return f'<div class="ring {cls}" style="--pct:{pct}deg;"><div class="ring-i">{score:.0f}</div></div>'


def workflow_stepper():
    steps = ["Upload CSV", "Set Criteria", "Run AI Scoring", "Review & Rank", "Shortlist", "Outreach"]
    html = '<div class="wf">'
    for i, s in enumerate(steps):
        html += f'<div class="wf-step"><div class="wf-num">{i+1}</div><div class="wf-txt">{s}</div></div>'
        if i < len(steps) - 1:
            html += f'<div class="wf-arr">{icon("arrow", size=14, color="#5a6478")}</div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)


def empty_state(icon_name, title, sub):
    st.markdown(f"""
        <div class="card" style="text-align:center;padding:30px;border:1px dashed #2a3550;">
            <div style="display:flex;justify-content:center;margin-bottom:10px;">{icon(icon_name, size=30, color="#3B82F6")}</div>
            <div style="font-size:15px;font-weight:600;color:#fff;">{title}</div>
            <div style="font-size:12.5px;color:#8b93a7;margin-top:5px;">{sub}</div>
        </div>
    """, unsafe_allow_html=True)
