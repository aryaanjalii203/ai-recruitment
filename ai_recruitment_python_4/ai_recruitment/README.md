# AI Recruitment Automation (Python / Streamlit)

An AI-assisted recruitment dashboard that scores, ranks, summarises and drafts
outreach for freelance candidates. Built with Python + Streamlit, with an
optional local Ollama LLM for summaries and outreach drafts. Runs entirely on
your machine — no paid APIs, no SaaS, no subscription.

## Run it (2 commands)

```
pip install -r requirements.txt
streamlit run app.py
```

It opens at http://localhost:8501. To stop it, press Ctrl+C.

## How to use it

1. **Dashboard** — click "Load sample data" to try it instantly, or go to Upload.
2. **Upload Candidates** — drag in a CSV (one row per candidate). Column names
   are auto-detected. Set your criteria (keywords, countries, rate band, JSS,
   English level), then hit **Run AI Scoring**.
3. **AI Scoring** — every candidate is scored, ranked and explained. Click any
   row for the full factor-by-factor breakdown and an AI summary.
4. **Shortlist** — the top 10 candidates, ready to export.
5. **Outreach** — generate a personalised message, then open it pre-filled in
   Gmail or your mail app. The tool never sends anything itself.
6. **Pipeline / Analytics / Reports** — track stages, view distributions, export.

## CSV columns (auto-detected)

name, profile_title, country, hourly_rate, job_success_score, total_earnings,
hours_worked, rating, reviews_count, portfolio_items, english_level,
talent_type, availability, profile_completeness, skills, profile_url

Missing columns are handled gracefully and reduce the completeness score.

## Optional — AI summaries & outreach (Ollama)

The app works fully without this; it falls back to clean templates. For real
AI-written text, install Ollama and pull a small model:

```
ollama pull qwen2.5:3b
ollama serve
```

The AI Scoring summary and Outreach draft will then use your local model.

## Notes

- All hiring decisions remain under human control.
- Scoring is deterministic and fully transparent (see the breakdown per candidate).
- Thresholds: Strong ≥ 70, Moderate 45–69, Weak < 45.
