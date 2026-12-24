# ResolveIQ BFSI — AI-Assisted Ticket Triage

**Workflow Automation · Built with Python**

**Appian Workflow Thinking + Python AI**

ResolveIQ BFSI is an AI-assisted ticket triage dashboard for banking support workflows. It takes a customer support message and turns it into a complete triage decision: category, priority, owning team, SLA, draft first response, saved ticket record, manager KPIs, analytics and routing visibility.

Built with synthetic data only. Draft responses require human approval.

## Why this project

In BFSI support operations, classification alone is not enough. A useful workflow must also decide urgency, route the ticket to the correct team, apply an SLA, prepare a safe first response and give managers operational visibility.

ResolveIQ combines Appian workflow thinking with Python and AI:

- Gemini AI understands the meaning of the customer message.
- Deterministic BFSI rules assign priority, team, SLA and draft response.
- SQLite stores submitted tickets.
- pandas and Altair power manager analytics.
- Streamlit presents a professional banking dashboard.
- Human approval remains part of the workflow.

## Measured accuracy

Evaluation was performed on a 30-ticket synthetic labelled dataset with varied wording and synonyms.

| Method | Correct | Accuracy |
|---|---:|---:|
| Keyword rules | 19 / 30 | 63.3% |
| Gemini AI | 30 / 30 | 100% |

This is a small synthetic evaluation set, used to compare approaches during development.

## Categories and BFSI routing

| Category | Priority | Team | SLA |
|---|---|---|---|
| Fraud concern | Urgent | Fraud team | 1 hour |
| Cards | Urgent | Card services team | 1 hour |
| Loans | Normal | Lending support team | 1 business day |
| Accounts | High | Digital banking support team | 4 hours |
| Personal info | Low | Account services team | 2 business days |
| General | Normal | General support team | 1 business day |

## Dashboard features

- Professional Appian-inspired banking UI with navy/white palette
- Small consistent colour system; semantic colours only for status and risk
- Gemini accuracy highlight in header
- Technology badges: Python, Gemini AI, Streamlit, pandas, SQLite, Altair, Docker
- Workflow strip: Customer Message → Gemini Classify → BFSI Routing → Draft Response → Human Approval
- Colour-accented KPI cards:
  - Total tickets
  - Urgent tickets
  - Fraud concern tickets
  - SLA at risk
  - Top category
- Triage form with example messages
- Classification method selector: Keyword rules / Gemini AI
- Result cards for category, priority, team and SLA
- Urgent priority differentiated with red highlight and immediate-action label
- Draft first response card with human-approval note
- Recent tickets panel on the right side
- Urgent recent tickets differentiated with red border/background and `URGENT · 1 HOUR SLA` pill
- High priority shown in amber, Normal in blue, Low in green
- Manager analytics:
  - Tickets by category
  - Tickets by priority
- BFSI routing board showing tickets and urgent count by team
- Sidebar workflow, safety note and author profile

## Technologies used

- Python
- Gemini AI via REST API using `requests`
- Streamlit
- pandas
- SQLite
- Altair
- REST APIs
- pytest
- Docker
- Git / GitHub
- python-dotenv

## Project structure

```text
resolveiq-bfsi-ticket-triage/
├── app.py                  # Streamlit dashboard UI
├── main.py                 # Keyword classification, BFSI routing rules, CSV triage
├── llm_classifier.py       # Gemini AI classifier with validation and fallback
├── evaluate.py             # Keyword-rule evaluation
├── evaluate_llm.py         # Gemini evaluation
├── analysis.py             # pandas analysis and summary reports
├── sql_practice.py         # SQLite and SQL practice queries
├── api_practice.py         # GitHub REST API practice with error handling
├── etl.py                  # ETL export from SQLite to CSV
├── test_main.py            # pytest tests for classification rules
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── data/
│   ├── sample_tickets.csv
│   ├── triaged_tickets.csv
│   ├── eval_tickets.csv
│   ├── category_summary.csv
│   ├── urgent_tickets.csv
│   └── submitted_tickets_export.csv
└── README.md
```

## How it works

1. User enters a synthetic banking customer message.
2. User selects Keyword rules or Gemini AI.
3. Classifier returns one category: Fraud concern, Cards, Loans, Accounts, Personal info or General.
4. BFSI routing rules assign priority, team, SLA and draft response.
5. Ticket is saved to SQLite table `submitted_tickets`.
6. Dashboard updates KPIs, recent tickets, analytics and routing board.
7. Human reviews and approves the draft response before any customer communication.

## Safety and reliability

- Synthetic data only; no real customer data.
- Gemini output is validated against the six allowed categories.
- Invalid or failed Gemini responses fall back to keyword classification.
- HTTP 429 rate-limit responses are retried.
- Gemini API key is stored locally in `.env` as `GEMINI_API_KEY` and is not committed to GitHub.
- Draft responses are not sent automatically; human approval is required.
- Fraud and card drafts avoid asking customers to share PIN or OTP.

## Run locally

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create a local `.env` file:

```text
GEMINI_API_KEY=your_gemini_api_key_here
```

Run the Streamlit app:

```powershell
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

## Run evaluations

Keyword-rule baseline:

```powershell
python evaluate.py
```

Gemini evaluation:

```powershell
python evaluate_llm.py
```

## Run tests

```powershell
pytest
```

## Docker

Build:

```powershell
docker build -t resolveiq .
```

Run:

```powershell
docker run -p 8501:8501 resolveiq
```

Open:

```text
http://localhost:8501
```

## Screenshots

Dashboard overview, recent tickets with urgent differentiation, manager analytics and BFSI routing board screenshots are prepared for LinkedIn/GitHub presentation.

## Roadmap

- RAG policy lookup using synthetic BFSI policy documents
- Grounded draft responses with source display
- AI agent tools with human approval and logging
- FastAPI backend separation
- Deployment and demo video

## Author

Vaishali Sri A R — Senior Software Engineer, Appian Certified Lead Developer (L3), BFSI workflow automation, Python and AI automation projects. Dubai, UAE.

GitHub: https://github.com/vaishalisri14/resolveiq-bfsi-ticket-triage