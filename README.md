# ResolveIQ — AI-Assisted BFSI Ticket Triage

**Workflow Automation · Built with Python**

ResolveIQ is a learning project that triages synthetic banking support tickets. It classifies each customer message by category, assigns a priority, owning team and SLA, drafts a first response for human review, and stores and reports the results.

> Synthetic data only — no real customer data is used. A human always approves the final reply before anything is sent.

## What it does

For each ticket, ResolveIQ:

1. **Classifies** the message into a category using keyword rules: Fraud concern, Cards, Loans, Accounts, Personal info, or General. Fraud is checked first, so a possible unauthorised payment always wins over other keywords.
2. **Assigns** a priority, team and SLA — for example, Fraud concern → Urgent → Fraud team → 1 hour.
3. **Drafts** a safe first response that acknowledges the customer, names the team handling it and gives the SLA timeframe, without promising an outcome.
4. **Stores and reports** the result — CSV files, SQLite database, summary reports and an ETL export.

Example: *"A payment I did not make appeared on my statement"* → **Fraud concern, Urgent, Fraud team, 1 hour**, with a draft reply that includes a reminder never to share a PIN or one-time codes.

## v3 — App version

- **Streamlit web app** (`app.py`): type a customer message in the browser, click **Triage ticket**, and see category, priority, team, SLA and draft response. Empty submissions show a warning instead of a misleading result.
- **Database storage**: every submitted ticket is saved to the `submitted_tickets` table in SQLite (`data/resolveiq.db`) with a timestamp, using parameterised queries (`?` placeholders) to prevent SQL injection.
- **Recent tickets table**: the app shows the last 10 saved tickets, newest first, loaded with pandas `read_sql` and displayed with `st.dataframe`.
- **ETL export** (`etl.py`): extracts submitted tickets from SQLite, transforms them with pandas (message cleaning, `is_urgent` flag, `submitted_date`), and loads `data/submitted_tickets_export.csv` with a category summary.
- **Docker**: `Dockerfile` (Python 3.10 slim, dependency layer caching, Streamlit on port 8501) and `.dockerignore` package the app to run identically anywhere.

## v2 — Data skills

- **pandas analysis** (`analysis.py`): loads triaged tickets into a DataFrame, counts by category/priority/team with `value_counts()`, filters Urgent tickets.
- **Saved reports**: `data/category_summary.csv` and `data/urgent_tickets.csv`.
- **SQL practice** (`sql_practice.py`): SQLite database with `GROUP BY` counts and a `WHERE` filter for Urgent tickets, validated against the pandas analysis.
- **API practice** (`api_practice.py`): calls GitHub's public API with `requests`, checks the status code, and handles unreachable-API errors with `try`/`except`.
- **Tests** (`test_main.py`): 7 pytest tests covering every category, the General fallback, and the fraud-wins-over-card edge case.

## How to run

Requires Python 3.10+.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

Other scripts:

```powershell
python main.py
python analysis.py
python sql_practice.py
python api_practice.py
python etl.py
pytest
```

### Run with Docker

```powershell
docker build -t resolveiq .
docker run -p 8501:8501 resolveiq
```

Then open `http://localhost:8501` in your browser.

## Roadmap

- ✅ **v1 — Python foundations:** CSV reading, keyword classification, priority/team/SLA routing, draft responses, results CSV and summary.
- ✅ **v2 — Data skills:** pandas analysis and reports, SQL with SQLite, public API calls with error handling, pytest tests.
- ✅ **v3 — App version:** Streamlit interface, database storage, recent tickets, ETL export, Dockerfile.
- **v4 — AI version:** LLM classification, RAG over sample policy documents, labelled test set, measured accuracy compared with the rules.
- **Capstone — AI agent:** tools for classify/policy lookup/drafting, human approval before sending, logging for review.

## About the author

Vaishali Sri — 5 years of Appian experience in the BFSI domain, building Python, data and AI skills through this project on the path from workflow automation toward AI-assisted operations.