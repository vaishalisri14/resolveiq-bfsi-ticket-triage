# ResolveIQ — AI-Assisted BFSI Ticket Triage

**Workflow Automation · Built with Python**

ResolveIQ classifies synthetic banking support tickets, assigns priority, team and SLA, drafts a first response for human review, and stores submitted tickets in SQLite. It offers two classification methods in a Streamlit web app: keyword rules and Google Gemini LLM, with measured accuracy on a labelled evaluation set.

> Synthetic data only. No real customer data is used. Draft responses require human approval before sending.

## Measured accuracy

Evaluation set: 30 labelled synthetic tickets, 5 per category (`data/eval_tickets.csv`), deliberately including varied wording and synonyms.

| Method | Correct | Accuracy |
| --- | ---: | ---: |
| Keyword rules (`evaluate.py`) | 19/30 | 63.3% |
| Google Gemini LLM (`evaluate_llm.py`) | 30/30 | 100% |

100% is on this small synthetic evaluation set, not a real-world production claim. The LLM prompt includes category definitions and examples; output is validated against the six allowed categories, with keyword-rule fallback if the API fails or is rate-limited after retries.

## Categories and routing

| Category | Priority | Team | SLA |
| --- | --- | --- | --- |
| Fraud concern | Urgent | Fraud team | 1 hour |
| Cards | Urgent | Card services team | 1 hour |
| Loans | Normal | Lending support team | 1 business day |
| Accounts | High | Digital banking support team | 4 hours |
| Personal info | Low | Account services team | 2 business days |
| General | Normal | General support team | 1 business day |

The classifier only chooses the category. Priority, team, SLA and draft response come from deterministic routing rules.

## Features

- **v1:** CSV ticket classification with keyword rules, priority/team/SLA routing, draft responses, results CSV and summary counts.
- **v2:** pandas analysis and saved reports, SQLite/SQL queries, GitHub API practice with error handling, pytest tests for classification rules.
- **v3:** Streamlit web app, SQLite storage of submitted tickets, recent-tickets table, ETL export to CSV, Dockerfile.
- **v4:** Labelled evaluation dataset and baseline measurement, Google Gemini LLM classifier via REST API, prompt engineering with definitions/examples, validation and rule fallback, rate-limit retry, method selector in the Streamlit app, measured accuracy comparison.

## Run locally

Requirements: Python 3.10+.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

For Gemini AI classification, create a free API key in Google AI Studio and store it in a local `.env` file (never commit it):

```text
GEMINI_API_KEY=your_key_here
```

Run the web app:

```powershell
streamlit run app.py
```

Open http://localhost:8501, choose **Keyword rules** or **Gemini AI**, paste a customer message and click **Triage ticket**.

Other scripts:

```powershell
python main.py
python analysis.py
python sql_practice.py
python api_practice.py
python evaluate.py
python evaluate_llm.py
python etl.py
pytest
```

Note: `evaluate_llm.py` calls the Gemini API once per evaluation ticket and pauses between calls to respect free-tier rate limits.

## Docker

```powershell
docker build -t resolveiq .
docker run -p 8501:8501 resolveiq
```

Open http://localhost:8501. For Gemini classification inside Docker, pass the key as an environment variable rather than baking it into the image.

## Roadmap

- [x] v1 — Rule-based CSV triage
- [x] v2 — pandas, SQL, APIs, tests
- [x] v3 — Streamlit app, database, ETL, Docker
- [x] v4 — Gemini LLM classification with measured accuracy
- [ ] RAG policy lookup to ground draft responses
- [ ] AI agent capstone with tools, logging and human approval

## Author

Vaishali Sri — 5 years of Appian experience in BFSI workflow automation, building Python and AI engineering skills through hands-on projects.