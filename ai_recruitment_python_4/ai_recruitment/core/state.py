"""
state.py — session state init + CSV ingestion that maps arbitrary
column names onto the canonical schema.
"""
import streamlit as st
from datetime import datetime
from core.scoring import DEFAULT_CONFIG, CANONICAL_COLUMNS

# Aliases so messy real-world CSVs map onto canonical columns
ALIASES = {
    "name": ["name", "full name", "candidate", "freelancer", "freelancer name"],
    "profile_title": ["profile_title", "title", "headline", "profile title", "job title", "role"],
    "country": ["country", "location", "region"],
    "hourly_rate": ["hourly_rate", "rate", "hourly rate", "$/hr", "rate ($/hr)"],
    "job_success_score": ["job_success_score", "jss", "job success", "job success score", "success score"],
    "total_earnings": ["total_earnings", "earnings", "total earned", "earned", "revenue"],
    "hours_worked": ["hours_worked", "hours", "total hours", "billed hours"],
    "rating": ["rating", "avg rating", "average rating", "stars"],
    "reviews_count": ["reviews_count", "reviews", "review count", "num reviews"],
    "portfolio_items": ["portfolio_items", "portfolio", "portfolios"],
    "english_level": ["english_level", "english", "english level", "english proficiency"],
    "talent_type": ["talent_type", "type", "talent type", "freelancer/agency"],
    "availability": ["availability", "available", "hours/week"],
    "profile_completeness": ["profile_completeness", "completeness", "complete"],
    "skills": ["skills", "skill", "skill set", "technologies", "expertise"],
    "profile_url": ["profile_url", "url", "link", "profile", "profile link"],
    "_email": ["email", "e-mail", "contact email", "_email"],
}


def _detect(cols, aliases):
    low = {c.lower().strip(): c for c in cols}
    for a in aliases:
        if a.lower() in low:
            return low[a.lower()]
    return None


def ingest_dataframe(df):
    """Map a pandas dataframe onto canonical row dicts."""
    cols = list(df.columns)
    mapping = {canon: _detect(cols, al) for canon, al in ALIASES.items()}
    rows = []
    for _, r in df.iterrows():
        row = {}
        for canon, src in mapping.items():
            if src is not None:
                val = r[src]
                row[canon] = "" if (val is None or str(val) == "nan") else val
            else:
                row[canon] = ""
        if not str(row.get("name", "")).strip():
            continue
        rows.append(row)
    detected = {k: v for k, v in mapping.items() if v}
    return rows, detected


def init_state():
    defaults = {
        "page": "Dashboard",
        "df": None,                 # raw uploaded rows (list of dicts)
        "scored": [],               # scored + ranked results
        "search": dict(DEFAULT_CONFIG["search_defaults"]),
        "cfg": {
            "weights": dict(DEFAULT_CONFIG["weights"]),
            "completeness": dict(DEFAULT_CONFIG["completeness"]),
            "benchmarks": dict(DEFAULT_CONFIG["benchmarks"]),
            "english_rank": dict(DEFAULT_CONFIG["english_rank"]),
        },
        "logs": [],
        "runs": [],
        "pipeline": {},            # candidate name -> stage
        "team": [],
        "focus_candidate": None,
        "llm_status": None,
        "drafts": {},              # candidate name -> outreach text
        "summaries": {},           # candidate name -> AI summary
        "last_upload_name": None,
        "outreach_target": None,
        "sender_name": "the hiring team",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def log(action, detail="", level="info"):
    ts = datetime.now().strftime("%H:%M:%S")
    st.session_state.logs.insert(0, {"time": ts, "action": action, "detail": detail, "level": level})


def full_config():
    """Assemble the cfg in the shape the scoring engine expects."""
    c = st.session_state.cfg
    return {
        "weights": c["weights"],
        "completeness": c["completeness"],
        "benchmarks": c["benchmarks"],
        "english_rank": c["english_rank"],
    }
