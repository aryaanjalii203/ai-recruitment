"""
scoring.py — deterministic weighted scoring engine.
Faithful Python port of the reference scoring.js. No platform access;
operates purely on rows uploaded via CSV.
"""
from __future__ import annotations
import re
import math

CANONICAL_COLUMNS = [
    "name", "profile_title", "country", "hourly_rate", "job_success_score",
    "total_earnings", "hours_worked", "rating", "reviews_count", "portfolio_items",
    "english_level", "talent_type", "availability", "profile_completeness", "skills", "profile_url",
]

DEFAULT_CONFIG = {
    "weights": {
        "keyword_relevance": 25, "title_relevance": 20, "country_match": 10, "rate_fit": 10,
        "job_success": 12, "earnings": 6, "hours_worked": 5, "rating": 6, "reviews": 3,
        "portfolio": 8, "english_level": 5,
    },
    "completeness": {"penalty_strength": 0.30, "flag_below": 80},
    "benchmarks": {
        "earnings_good": 50000, "hours_good": 3000, "reviews_good": 30,
        "job_success_good": 95, "rating_good": 4.9, "portfolio_good": 6,
    },
    "english_rank": {"Basic": 1, "Conversational": 2, "Fluent": 3, "Native or Bilingual": 4},
    "search_defaults": {
        "keywords": "python, automation, streamlit",
        "target_countries": "India, Pakistan, Philippines, Bangladesh",
        "min_rate": 5, "max_rate": 35, "min_job_success": 80,
        "min_english": "Conversational", "talent_type": "Any", "max_results": 500,
    },
}

FACTOR_LABELS = {
    "keyword_relevance": "Keyword Relevance",
    "title_relevance": "Title Relevance",
    "country_match": "Country Match",
    "rate_fit": "Rate Fit",
    "job_success": "Job Success",
    "earnings": "Earnings",
    "hours_worked": "Hours Worked",
    "rating": "Rating",
    "reviews": "Reviews",
    "portfolio": "Portfolio",
    "english_level": "English Level",
}


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def _tokenize(t) -> set:
    if not isinstance(t, str):
        return set()
    return {w for w in re.split(r"[\s,;/|]+", t.lower()) if len(w) > 1}


def _sf(v, d=0.0) -> float:
    if v is None or v == "":
        return d
    try:
        n = float(re.sub(r"[$%,]", "", str(v)).strip())
        return n
    except (ValueError, TypeError):
        return d


def _inter(a: set, b: set) -> list:
    return [x for x in a if x in b]


def _kw_relevance(row, kws):
    if not kws:
        return 0.5, "no keywords set"
    pool = _tokenize(row.get("skills", "")) | _tokenize(row.get("profile_title", ""))
    if not pool:
        return 0.0, "no skills/title to match"
    hits = _inter(kws, pool)
    return _clamp01(len(hits) / len(kws)), f"matched {len(hits)}/{len(kws)}: {', '.join(hits) or 'none'}"


def _title_relevance(row, kws):
    if not kws:
        return 0.5, "no keywords set"
    title = _tokenize(row.get("profile_title", ""))
    if not title:
        return 0.0, "no profile title"
    hits = _inter(kws, title)
    return _clamp01(len(hits) / len(kws)), f"title matches {len(hits)}/{len(kws)} keyword(s)"


def _country_match(row, targets):
    if not targets:
        return 1.0, "no country filter"
    c = str(row.get("country", "")).strip().lower()
    if not c:
        return 0.0, "country missing"
    ok = any(t.strip().lower() == c for t in targets)
    return (1.0, f"{row.get('country')} in target list") if ok else (0.0, f"{row.get('country')} outside target list")


def _rate_fit(row, lo, hi):
    r = _sf(row.get("hourly_rate"))
    if r <= 0:
        return 0.3, "rate not listed"
    if lo <= r <= hi:
        return 1.0, f"${r:g}/hr within ${lo:g}-${hi:g}"
    if r < lo:
        return _clamp01(1 - (lo - r) / max(lo, 1)), f"${r:g}/hr below band"
    return _clamp01(1 - (r - hi) / max(hi, 1)), f"${r:g}/hr above band"


def _bench(v, good):
    return 0.0 if good <= 0 else _clamp01(v / good)


def _english(row, minimum, rank):
    lvl = str(row.get("english_level", "")).strip()
    cand = rank.get(lvl, 0)
    floor = rank.get(minimum, 0)
    mx = max(rank.values())
    if cand == 0:
        return 0.3, "english not listed"
    if cand >= floor:
        return _clamp01(cand / mx), f"{lvl} (>= {minimum})"
    return _clamp01((cand / max(floor, 1)) * 0.5), f"{lvl} (below {minimum})"


def score_candidate(row, search, cfg=DEFAULT_CONFIG):
    kws = _tokenize(search.get("keywords", ""))
    targets = [c for c in str(search.get("target_countries", "")).split(",") if c.strip()]
    lo, hi = _sf(search.get("min_rate"), 0), _sf(search.get("max_rate"), 9999)
    b = cfg["benchmarks"]

    subs = {
        "keyword_relevance": _kw_relevance(row, kws),
        "title_relevance": _title_relevance(row, kws),
        "country_match": _country_match(row, targets),
        "rate_fit": _rate_fit(row, lo, hi),
        "job_success": (_bench(_sf(row.get("job_success_score")), b["job_success_good"]), f"JSS {_sf(row.get('job_success_score')):g}%"),
        "earnings": (_bench(_sf(row.get("total_earnings")), b["earnings_good"]), f"${_sf(row.get('total_earnings')):,.0f} earned"),
        "hours_worked": (_bench(_sf(row.get("hours_worked")), b["hours_good"]), f"{_sf(row.get('hours_worked')):,.0f} hrs"),
        "rating": (_bench(_sf(row.get("rating")), b["rating_good"]), f"{_sf(row.get('rating')):g} avg rating"),
        "reviews": (_bench(_sf(row.get("reviews_count")), b["reviews_good"]), f"{round(_sf(row.get('reviews_count')))} reviews"),
        "portfolio": (_bench(_sf(row.get("portfolio_items")), b["portfolio_good"]), f"{round(_sf(row.get('portfolio_items')))} portfolio items"),
        "english_level": _english(row, search.get("min_english", "Basic"), cfg["english_rank"]),
    }

    total_w = sum(cfg["weights"].values()) or 1
    base = 0.0
    factors = []
    for k, (sub, note) in subs.items():
        w = cfg["weights"].get(k, 0)
        nw = w / total_w
        contribution = sub * nw * 100
        base += contribution
        factors.append({
            "name": k, "label": FACTOR_LABELS.get(k, k),
            "sub_score": round(sub, 3), "weight": round(nw, 3),
            "contribution": round(contribution, 2), "note": note,
        })

    completeness = _sf(row.get("profile_completeness"), -1)
    missing = [c for c in CANONICAL_COLUMNS if c != "profile_url" and not str(row.get(c, "")).strip()]
    if completeness < 0:
        filled = len([c for c in CANONICAL_COLUMNS if str(row.get(c, "")).strip()])
        completeness = round(100 * filled / len(CANONICAL_COLUMNS), 1)

    strength = cfg["completeness"]["penalty_strength"]
    overall = round(base * (1 - strength * (1 - completeness / 100)), 2)

    factors.sort(key=lambda x: x["contribution"], reverse=True)
    return {
        "name": str(row.get("name", "Unknown")),
        "overall": overall, "base": round(base, 2), "completeness": completeness,
        "incomplete": completeness < cfg["completeness"]["flag_below"],
        "missing": missing, "factors": factors, "row": row,
    }


def score_all(rows, search, cfg=DEFAULT_CONFIG):
    filtered = rows
    tt = search.get("talent_type")
    if tt and tt != "Any":
        filtered = [r for r in rows if str(r.get("talent_type", "")).lower() == tt.lower()]
    scored = [score_candidate(r, search, cfg) for r in filtered]
    scored.sort(key=lambda x: x["overall"], reverse=True)
    capped = scored[: int(search.get("max_results", 60))]
    for i, s in enumerate(capped):
        s["rank"] = i + 1
    return capped


# Match tier helpers (thresholds match reference: 70 / 45)
def tier(overall):
    if overall >= 70:
        return "strong"
    if overall >= 45:
        return "moderate"
    return "weak"
