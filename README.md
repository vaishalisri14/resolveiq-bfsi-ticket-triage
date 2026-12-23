# ResolveIQ — AI-Assisted BFSI Ticket Triage

Workflow automation for banking support tickets, built with Python.

ResolveIQ reads customer support messages, classifies each ticket into a
BFSI category, assigns a priority, team and SLA, drafts a first response
for a human agent to approve, writes the results to a CSV file, and
prints a summary by category and priority.

> This is a learning project using synthetic (made-up) tickets only.
> No real customer data is used, and a human always approves the final
> reply before anything is sent.

## What v1 does

- Reads tickets from `data/sample_tickets.csv`
- Classifies each message with keyword rules into one of:
  Fraud concern, Cards, Loans, Accounts, Personal info, General
- Looks up priority, team, SLA and a draft response for the category
  from a rules dictionary (`TRIAGE_RULES`)
- Writes full results to `data/triaged_tickets.csv`
- Prints a summary: total tickets, counts by category and by priority

Example: "A payment I did not make appeared on my statement"
→ Fraud concern · Urgent · Fraud team · 1 hour, with a draft reply
flagging the payment for urgent review.

## How to run

Requires Python 3.10+.

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python main.py

## Sample summary output

    Total tickets: 5
    Cards - 1
    Loans - 1
    Accounts - 1
    Fraud concern - 1
    Personal info - 1
    Urgent - 2
    Normal - 1
    High - 1
    Low - 1

## Roadmap

- v1 (done): Python CLI — keyword classification, routing rules,
  draft responses, CSV output, summary counts
- v2: Data skills — pandas, SQL, APIs, tests
- v3: App version — Streamlit/FastAPI interface, database, Docker
- v4: AI version — LLM classification with measured accuracy, RAG
  over sample policy documents
- Capstone: AI agent with tools, human approval and logging

## About the author

Built by Vaishali Sri — 5 years of Appian experience in the BFSI
domain, now building Python and AI skills by turning workflow
automation experience into working software, one version at a time.