# ResolveIQ — AI-Assisted BFSI Ticket Triage

**Workflow Automation · Built with Python**

ResolveIQ is a learning project that triages synthetic banking support tickets. It reads customer messages from a CSV file, classifies each ticket by category, assigns a priority, owning team and SLA, drafts a first response for human review, and writes the results to a CSV file with a summary.

> Synthetic data only — no real customer data is used. A human always approves the final reply before anything is sent.

## What it does

For each ticket, ResolveIQ:

1. **Classifies** the message into a category using keyword rules: Fraud concern, Cards, Loans, Accounts, Personal info, or General. Fraud is checked first, so a possible unauthorised payment always wins over other keywords.
2. **Assigns** a priority, team and SLA — for example, Fraud concern → Urgent → Fraud team → 1 hour.
3. **Drafts** a safe first response that acknowledges the customer, names the team handling it and gives the SLA timeframe, without promising an outcome.
4. **Writes** the results to `data/triaged_tickets.csv` and prints a summary of ticket volumes by category and priority.

Example: *"A payment I did not make appeared on my statement"* → **Fraud concern, Urgent, Fraud team, 1 hour**, with a draft reply that includes a reminder never to share a PIN or one-time codes.

## v2 — Data skills

- **pandas analysis** (`analysis.py`): loads the triaged tickets into a DataFrame, counts tickets by category, priority and team with `value_counts()`, and filters Urgent tickets.
- **Saved reports**: `data/category_summary.csv` (ticket count per category) and `data/urgent_tickets.csv` (full Urgent tickets ready for action).
- **SQL practice** (`sql_practice.py`): loads the tickets into a SQLite database (`data/resolveiq.db`, table `tickets`) and answers the same questions with SQL — `GROUP BY` counts and a `WHERE` filter for Urgent tickets — validating SQL results against the pandas analysis.
- **API practice** (`api_practice.py`): calls GitHub's public API with `requests`, checks the status code before using the JSON response, and handles unreachable-API errors with `try`/`except` so the program shows a friendly message instead of crashing.
- **Tests** (`test_main.py`): 7 pytest tests covering every category, the General fallback, and the fraud-wins-over-card edge case.

## How to run

Requires Python 3.10+.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
python analysis.py
python sql_practice.py
python api_practice.py
pytest
```

Sample summary from `main.py`:

```
Total tickets: 5
Cards 1, Loans 1, Accounts 1, Fraud concern 1, Personal info 1
Urgent 2, Normal 1, High 1, Low 1
```

## Roadmap

- ✅ **v1 — Python foundations:** CSV reading, keyword classification, priority/team/SLA routing, draft responses, results CSV and summary.
- ✅ **v2 — Data skills:** pandas analysis and reports, SQL with SQLite, public API calls with error handling, pytest tests.
- **v3 — App version:** Streamlit/FastAPI interface, database storage, ETL step, Docker basics, demo.
- **v4 — AI version:** LLM classification, RAG over sample policy documents, labelled test set, measured accuracy compared with the rules.
- **Capstone — AI agent:** tools for classify/policy lookup/drafting, human approval before sending, logging for review.

## About the author

Vaishali Sri — 5 years of Appian experience in the BFSI domain, building Python, data and AI skills through this project on the path from workflow automation toward AI-assisted operations.