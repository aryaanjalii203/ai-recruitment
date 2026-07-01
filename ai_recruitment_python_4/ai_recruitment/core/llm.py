"""
llm.py — local Ollama integration with template fallback.
Ported from the reference llm.js. No paid APIs; works fully without Ollama.
"""
from __future__ import annotations
import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434"
MODEL = "qwen2.5:3b"


def check_ollama():
    try:
        req = urllib.request.Request(f"{OLLAMA_URL}/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode())
        models = [m.get("name", "") for m in data.get("models", [])]
        base = MODEL.split(":")[0]
        if any(m.startswith(base) for m in models):
            return {"ok": True, "msg": f"Ollama ready — {MODEL}"}
        return {"ok": False, "msg": f"Pull model: ollama pull {MODEL}"}
    except Exception:
        return {"ok": False, "msg": "Ollama offline — using templates"}


def _generate(prompt: str):
    try:
        body = json.dumps({
            "model": MODEL, "prompt": prompt, "stream": False,
            "options": {"temperature": 0.4},
        }).encode()
        req = urllib.request.Request(
            f"{OLLAMA_URL}/api/generate", data=body,
            headers={"Content-Type": "application/json"}, method="POST",
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode())
        return (data.get("response", "") or "").strip() or None
    except Exception:
        return None


def candidate_summary(cs, search):
    row = cs.get("row", {})
    prompt = (
        "You are a recruitment analyst. In 2-3 plain sentences, summarise why this freelancer "
        "does or does not fit the search. Be specific and neutral. No bullet points, no markdown.\n\n"
        f"Search keywords: {search.get('keywords','')}\nTarget countries: {search.get('target_countries','')}\n"
        f"Candidate: {cs.get('name')}\nTitle: {row.get('profile_title','')}\nCountry: {row.get('country','')}\n"
        f"Rate: ${row.get('hourly_rate','?')}/hr\nJSS: {row.get('job_success_score','?')}%\nSkills: {row.get('skills','')}\n"
        f"Overall score: {cs.get('overall')}/100 (completeness {cs.get('completeness')}%)\n"
    )
    out = _generate(prompt)
    return out or _template_summary(cs)


def _template_summary(cs):
    row = cs.get("row", {})
    top = ", ".join(f["label"].lower() for f in cs.get("factors", [])[:3])
    fit = "strong" if cs["overall"] >= 70 else "moderate" if cs["overall"] >= 45 else "weak"
    line = (
        f"{cs['name']} is a {fit} match at {cs['overall']:.0f}/100, driven mainly by {top}. "
        f"Listed as \"{row.get('profile_title','n/a')}\" from {row.get('country','n/a')} at "
        f"${row.get('hourly_rate','?')}/hr with a {row.get('job_success_score','?')}% JSS."
    )
    if cs.get("incomplete"):
        miss = ", ".join(cs.get("missing", [])[:4]) or "minor fields"
        line += f" Profile is {cs['completeness']}% complete — missing: {miss}."
    return line


def outreach_draft(cs, search, sender="the hiring team"):
    row = cs.get("row", {})
    prompt = (
        "Write a short, warm, professional outreach message inviting this freelancer to discuss a role. "
        "80-110 words. Reference one concrete thing from their profile. Plain text only, no markdown, no emojis. "
        "End with a soft call to action.\n\n"
        f"Sender: {sender}\nRole keywords: {search.get('keywords','')}\nCandidate name: {cs.get('name')}\n"
        f"Title: {row.get('profile_title','')}\nSkills: {row.get('skills','')}\n"
    )
    out = _generate(prompt)
    return out or _template_outreach(cs, search, sender)


def _template_outreach(cs, search, sender):
    row = cs.get("row", {})
    first = cs["name"].split(" ")[0] if cs.get("name") and cs["name"] != "Unknown" else "there"
    kw = (search.get("keywords", "your area").split(",")[0]).strip()
    return (
        f"Hi {first}, I came across your profile and your work as {row.get('profile_title','a freelancer')} "
        f"stood out, especially your experience with {kw}. We're sourcing someone for a project that lines up "
        f"closely with your background, and your track record looks like a good fit. If you're open to it, I'd "
        f"love to share a few details and hear whether the timing works for you. Would you be available for a "
        f"short conversation this week?\n\nBest regards,\n{sender}"
    )


def gmail_compose_url(to, subject, body):
    from urllib.parse import quote
    url = "https://mail.google.com/mail/?view=cm&fs=1"
    if to:
        url += f"&to={quote(to)}"
    url += f"&su={quote(subject)}&body={quote(body)}"
    return url


def mailto_url(to, subject, body):
    from urllib.parse import quote
    return f"mailto:{quote(to)}?subject={quote(subject)}&body={quote(body)}"
