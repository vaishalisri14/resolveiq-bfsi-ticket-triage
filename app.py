import streamlit as st

from main import TRIAGE_RULES, classify_ticket

st.title("ResolveIQ — AI-Assisted BFSI Ticket Triage")
st.write("Paste a customer message and click Triage ticket.")

message = st.text_area("Customer message")

if st.button("Triage ticket"):
    if message.strip():
        category = classify_ticket(message)
        rule = TRIAGE_RULES[category]
        st.write(f"Category: {category}")
        st.write(f"Priority: {rule['priority']}")
        st.write(f"Team: {rule['team']}")
        st.write(f"SLA: {rule['sla']}")
        st.write(f"Response: {rule['response']}")
    else:
        st.warning("Please enter a customer message first.")
