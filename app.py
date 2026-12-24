import streamlit as st
import sqlite3
from datetime import datetime
import pandas as pd
from main import TRIAGE_RULES, classify_ticket
from llm_classifier import classify_with_llm

def save_ticket(message, category,priority,team,sla, response, created_at):
    conn = sqlite3.connect("data/resolveiq.db")
    conn.execute("""create table if not exists submitted_tickets(id integer primary key autoincrement,
    message text, 
    category text,
    priority text,
    team text,
    sla text, 
    response text,
    created_at text
    ) """)

    conn.execute(
        "INSERT INTO submitted_tickets (message, category, priority, team, sla, response, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (message, category, priority, team, sla, response, created_at)
    )

    conn.commit()
    conn.close()

def load_recent_tickets():
    conn = sqlite3.connect("data/resolveiq.db")
    conn.execute("""create table if not exists submitted_tickets(id integer primary key autoincrement,
        message text, 
        category text,
        priority text,
        team text,
        sla text, 
        response text,
        created_at text
        ) """)
    df = pd.read_sql("""SELECT id, message, category, priority, team, sla, created_at from submitted_tickets 
          order by id desc limit 10""",con=conn)

    conn.close()
    return df

st.title("ResolveIQ — AI-Assisted BFSI Ticket Triage")
st.write("Paste a customer message and click Triage ticket.")

method = st.radio("Classification method", ["Keyword rules", "Gemini AI"])

message = st.text_area("Customer message")

if st.button("Triage ticket"):
    if message.strip():
        if method == "Gemini AI":
            with st.spinner("Asking Gemini..."):
                category = classify_with_llm(message)
        else:
            category = classify_ticket(message)

        rule = TRIAGE_RULES[category]
        save_ticket(message, category, rule["priority"], rule["team"], rule["sla"], rule["response"], datetime.now().isoformat())
        st.success("Ticket saved.")
        st.write(f"Category: {category}")
        st.write(f"Priority: {rule['priority']}")
        st.write(f"Team: {rule['team']}")
        st.write(f"SLA: {rule['sla']}")
        st.write(f"Response: {rule['response']}")
    else:
        st.warning("Please enter a customer message first.")

st.subheader("Recent tickets")
recent = load_recent_tickets()

if recent.empty:
    st.write("No tickets saved yet.")
else:
    st.dataframe(recent)