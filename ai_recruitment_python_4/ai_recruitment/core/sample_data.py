"""
sample_data.py — demo candidate rows and CSV template,
ported from the reference sampleData.js.
"""
from core.scoring import CANONICAL_COLUMNS

SAMPLE_ROWS = [
    {"name": "Alex Johnson", "profile_title": "Python Automation & Streamlit Developer", "country": "India", "hourly_rate": 18, "job_success_score": 98, "total_earnings": 42000, "hours_worked": 2600, "rating": 4.9, "reviews_count": 41, "portfolio_items": 7, "english_level": "Fluent", "talent_type": "Freelancer", "availability": "More than 30 hrs/week", "profile_completeness": 95, "skills": "python, streamlit, automation, pandas", "profile_url": "https://www.upwork.com/freelancers/~example1", "_email": "alex.johnson@example.com"},
    {"name": "Maria Cruz", "profile_title": "Web Scraping & Data Engineer", "country": "Philippines", "hourly_rate": 25, "job_success_score": 89, "total_earnings": 18000, "hours_worked": 1200, "rating": 4.7, "reviews_count": 15, "portfolio_items": 3, "english_level": "Fluent", "talent_type": "Freelancer", "availability": "Less than 30 hrs/week", "profile_completeness": 70, "skills": "python, scrapy, etl, sql", "profile_url": "https://www.upwork.com/freelancers/~example2", "_email": "maria.cruz@example.com"},
    {"name": "Rahul Mehta", "profile_title": "Full-Stack Python & Streamlit Engineer", "country": "India", "hourly_rate": 22, "job_success_score": 94, "total_earnings": 31000, "hours_worked": 1900, "rating": 4.8, "reviews_count": 28, "portfolio_items": 5, "english_level": "Fluent", "talent_type": "Freelancer", "availability": "More than 30 hrs/week", "profile_completeness": 88, "skills": "python, streamlit, automation, fastapi, docker", "profile_url": "https://www.upwork.com/freelancers/~example3", "_email": "rahul.mehta@example.com"},
    {"name": "Sara Ahmed", "profile_title": "Data Analyst & Dashboard Developer", "country": "Pakistan", "hourly_rate": 15, "job_success_score": 82, "total_earnings": 9000, "hours_worked": 700, "rating": 4.6, "reviews_count": 9, "portfolio_items": 2, "english_level": "Conversational", "talent_type": "Freelancer", "availability": "More than 30 hrs/week", "profile_completeness": 60, "skills": "python, pandas, powerbi, excel", "profile_url": "https://www.upwork.com/freelancers/~example4", "_email": "sara.ahmed@example.com"},
    {"name": "James Wu", "profile_title": "Senior Automation Architect", "country": "United States", "hourly_rate": 65, "job_success_score": 99, "total_earnings": 120000, "hours_worked": 4200, "rating": 5.0, "reviews_count": 60, "portfolio_items": 10, "english_level": "Native or Bilingual", "talent_type": "Freelancer", "availability": "Less than 30 hrs/week", "profile_completeness": 100, "skills": "python, automation, ci/cd, aws, kubernetes", "profile_url": "https://www.upwork.com/freelancers/~example5", "_email": "james.wu@example.com"},
    {"name": "Priya Nair", "profile_title": "Python Developer | Bot & Workflow Automation", "country": "India", "hourly_rate": 20, "job_success_score": 91, "total_earnings": 24000, "hours_worked": 1500, "rating": 4.8, "reviews_count": 22, "portfolio_items": 6, "english_level": "Fluent", "talent_type": "Freelancer", "availability": "More than 30 hrs/week", "profile_completeness": 92, "skills": "python, automation, selenium, streamlit, n8n", "profile_url": "https://www.upwork.com/freelancers/~example6", "_email": "priya.nair@example.com"},
    {"name": "Tariq Hassan", "profile_title": "Backend Engineer", "country": "Bangladesh", "hourly_rate": 12, "job_success_score": 76, "total_earnings": 5000, "hours_worked": 400, "rating": 4.3, "reviews_count": 5, "portfolio_items": 1, "english_level": "Conversational", "talent_type": "Freelancer", "availability": "More than 30 hrs/week", "profile_completeness": 45, "skills": "python, django, sql", "profile_url": "https://www.upwork.com/freelancers/~example7", "_email": "tariq.hassan@example.com"},
    {"name": "Elena Volkova", "profile_title": "Automation & Data Pipeline Specialist", "country": "Ukraine", "hourly_rate": 35, "job_success_score": 96, "total_earnings": 58000, "hours_worked": 3100, "rating": 4.9, "reviews_count": 38, "portfolio_items": 8, "english_level": "Fluent", "talent_type": "Agency", "availability": "More than 30 hrs/week", "profile_completeness": 90, "skills": "python, airflow, etl, automation, spark", "profile_url": "https://www.upwork.com/freelancers/~example8", "_email": "elena.volkova@example.com"},
]


def template_csv() -> str:
    # Include an optional "email" column so Gmail outreach can pre-fill the recipient.
    cols = CANONICAL_COLUMNS + ["email"]
    header = ",".join(cols)
    rows = []
    for r in SAMPLE_ROWS[:2]:
        cells = []
        for c in cols:
            v = str(r.get("_email", "") if c == "email" else r.get(c, ""))
            cells.append(f'"{v}"' if "," in v else v)
        rows.append(",".join(cells))
    return "\n".join([header] + rows)


def rows_to_csv(rows, columns) -> str:
    header = ",".join(columns)
    body = []
    for r in rows:
        cells = []
        for c in columns:
            v = str(r.get(c, ""))
            cells.append(f'"{v}"' if "," in v else v)
        body.append(",".join(cells))
    return "\n".join([header] + body)
