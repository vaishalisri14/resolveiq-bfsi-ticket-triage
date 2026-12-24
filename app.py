import streamlit as st
import sqlite3
from datetime import datetime
from html import escape
import pandas as pd
import altair as alt
from main import TRIAGE_RULES, classify_ticket
from llm_classifier import classify_with_llm

st.set_page_config(
    page_title="ResolveIQ BFSI",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #EBF1F7; color: #102A43; }
    .block-container { padding-top: 1rem; padding-bottom: 1.5rem; padding-left: 1rem; padding-right: 1rem; max-width: 100%; }
    header[data-testid="stHeader"] { background: transparent; }
    h1, h2, h3, p, label, .stMarkdown { color: #102A43 !important; }
    section[data-testid="stSidebar"] { background: #17202B; }
    section[data-testid="stSidebar"][aria-expanded="true"] { min-width: 260px; max-width: 260px; }
    section[data-testid="stSidebar"] * { color: white !important; }
    div[data-testid="collapsedControl"],
    button[data-testid="stExpandSidebarButton"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        color: white !important;
        background: #0B2C4A !important;
        z-index: 1000001 !important;
    }
    div[data-testid="collapsedControl"] {
        border-radius: 0 10px 10px 0 !important;
        top: 70px !important;
        left: 0 !important;
    }
    div[data-testid="collapsedControl"] button { color: white !important; }

    .resolveiq-header {
        background: #17202B;
        color: white; padding: 20px 26px; border-radius: 18px;
        margin-bottom: 16px; border-bottom: 4px solid #1D659C;
        box-shadow: 0 10px 28px rgba(11,44,74,0.22);
    }
    .resolveiq-title { font-size: 32px; font-weight: 850; color: white; margin: 0; }
    .resolveiq-subtitle { font-size: 16px; color: #E3EEF9; margin-top: 6px; }
    .badge {
        display: inline-block; background: rgba(255,255,255,0.16); color: white;
        padding: 5px 11px; border-radius: 999px; font-size: 12px; font-weight: 700;
        margin-right: 6px; margin-top: 14px; border: 1px solid rgba(255,255,255,0.32);
    }
    .accuracy-strip {
        background: white;
        border-left: 7px solid #1D659C; padding: 13px 17px; border-radius: 12px;
        margin-bottom: 14px; color: #0B2C4A; font-weight: 800;
    }
    .workflow-strip {
        background: white; border: 1px solid #D0D5DD; border-radius: 14px;
        padding: 14px 18px; margin-bottom: 18px; color: #0B2C4A;
        font-weight: 800; text-align: center; box-shadow: 0 4px 14px rgba(16,42,67,0.06);
    }
    .kpi-card {
        background: white; color: #102A43; border: 1px solid #D0D5DD;
        border-top: 5px solid #1D659C;
        border-radius: 16px; padding: 15px 17px; min-height: 96px;
        box-shadow: 0 4px 14px rgba(16,42,67,0.06);
    }
    .kpi-label { font-size: 13px; font-weight: 800; text-transform: uppercase; color: #475467; }
    .kpi-value { font-size: 30px; font-weight: 900; margin-top: 8px; line-height: 1; color: #17202B; }
    .kpi-note { font-size: 13px; margin-top: 8px; color: #667085; }
    .kpi-blue { border-top-color: #1D659C; }
    .kpi-red { border-top-color: #B42318; }
    .kpi-purple { border-top-color: #6941C6; }
    .kpi-teal { border-top-color: #067647; }
    .kpi-gold { border-top-color: #B54708; color: #102A43; }

    .card {
        background: white; border: 1px solid #D0D5DD; border-radius: 16px;
        padding: 18px; min-height: 118px; box-shadow: 0 5px 16px rgba(16,42,67,0.07);
    }
    .card-label { font-size: 13px; color: #627D98; font-weight: 800; text-transform: uppercase; }
    .card-value { font-size: 25px; color: #0B2C4A; font-weight: 900; margin-top: 9px; }
    .urgent-card {
        background: white;
        border: 2px solid #B42318; border-radius: 16px; padding: 18px; min-height: 118px;
        box-shadow: 0 8px 22px rgba(180,35,24,0.08);
    }
    .draft-card {
        background: white; border-left: 7px solid #B54708;
        border-radius: 14px; padding: 17px 19px; margin-top: 16px; color: #102A43;
    }
    .ticket-item {
        border: 1px solid #E3EAF2; border-left: 6px solid #1D659C;
        border-radius: 12px; padding: 12px 13px; margin-bottom: 11px; background: white;
    }
    .ticket-urgent {
        border: 2px solid #B42318; border-left: 8px solid #B42318;
        background: white;
    }
    .ticket-high { border-left: 8px solid #B54708; background: white; }
    .pill {
        display: inline-block; padding: 3px 9px; border-radius: 999px;
        font-size: 11px; font-weight: 900; color: white; margin-right: 5px;
    }
    .pill-urgent { background: #B42318; }
    .pill-high { background: #B54708; }
    .pill-normal { background: #1D659C; }
    .pill-low { background: #067647; }
    .pill-category { background: #0B2C4A; }
    div[data-testid="stTextArea"] textarea {
        background-color: white !important; color: #102A43 !important;
        border: 1px solid #BCCCDC !important; border-radius: 14px !important;
        font-size: 16px !important;
    }
    .stButton > button {
        border-radius: 11px; font-weight: 800;
        border: 1px solid #1D659C; color: #0B2C4A; background: white;
    }
    button[kind="primary"] {
        background-color: #1D659C !important;
        color: white !important;
        border: 1px solid #1D659C !important;
        padding: 0.65rem 1rem !important;
        font-size: 16px !important;
    }
    button[kind="primary"] p { color: inherit !important; font-size: inherit; }
    button[kind="primary"]:hover {
        background-color: #174F7A !important;
        border-color: #174F7A !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def save_ticket(message, category, priority, team, sla, response, created_at):
    conn = sqlite3.connect("data/resolveiq.db")
    conn.execute(
        """CREATE TABLE IF NOT EXISTS submitted_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT, category TEXT, priority TEXT, team TEXT,
            sla TEXT, response TEXT, created_at TEXT
        )"""
    )
    conn.execute(
        "INSERT INTO submitted_tickets (message, category, priority, team, sla, response, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (message, category, priority, team, sla, response, created_at),
    )
    conn.commit()
    conn.close()


def load_tickets(limit=None):
    conn = sqlite3.connect("data/resolveiq.db")
    conn.execute(
        """CREATE TABLE IF NOT EXISTS submitted_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT, category TEXT, priority TEXT, team TEXT,
            sla TEXT, response TEXT, created_at TEXT
        )"""
    )
    query = "SELECT id, message, category, priority, team, sla, created_at FROM submitted_tickets ORDER BY id DESC"
    if limit:
        query += f" LIMIT {limit}"
    df = pd.read_sql(query, con=conn)
    conn.close()
    return df


def kpi_card(css_class, label, value, note):
    st.markdown(
        f"""
        <div class="kpi-card {css_class}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Sidebar
with st.sidebar:
    st.title("ResolveIQ BFSI")
    st.write("AI-Assisted Ticket Triage")
    st.markdown("---")
    method = st.radio("Classification method", ["Keyword rules", "Gemini AI"], index=1)
    st.markdown("---")
    st.subheader("Workflow")
    st.write("1. Customer message")
    st.write("2. Gemini / rules classify")
    st.write("3. BFSI routing")
    st.write("4. Draft response")
    st.write("5. Human approval")
    st.markdown("---")
    #st.info("Synthetic data only. Drafts require human approval.")
    st.caption("Vaishali Sri A R · Senior Software Engineer · Appian Lead Developer (L3) · Python & AI Automation · BFSI")

# Header
st.markdown(
    """
    <div class="resolveiq-header">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;">
            <div>
                <div class="resolveiq-title">ResolveIQ BFSI</div>
                <div class="resolveiq-subtitle">AI-Assisted Ticket Triage · Workflow Automation · Appian Workflow Thinking + Python AI</div>
               <span class="badge">Python</span>
<span class="badge">Gemini AI</span>
<span class="badge">Streamlit</span>
<span class="badge">pandas</span>
<span class="badge">SQLite</span>
<span class="badge">Altair</span>
<span class="badge">Docker</span>
            </div>
            <div style="background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.18);border-radius:14px;padding:14px 18px;min-width:230px;">
                <div style="font-size:12px;font-weight:800;letter-spacing:0.08em;color:#B9D2E8;">GEMINI ACCURACY</div>
                <div style="font-size:34px;font-weight:900;color:white;line-height:1.1;">100%</div>
                <div style="font-size:13px;color:#D7E3F0;">Rules baseline 63.3% · synthetic eval</div>
            </div>
        </div>
    </div>
    <div class="accuracy-strip">
        Measured accuracy: Keyword rules 63.3% → Gemini 100% on 30-ticket synthetic evaluation set
    </div>
    <div class="workflow-strip">
        Customer Message → Gemini Classify → BFSI Routing → Draft Response → Human Approval
    </div>
    """,
    unsafe_allow_html=True,
)

all_tickets = load_tickets()
recent = load_tickets(limit=8)

# KPI row
if all_tickets.empty:
    total = urgent = fraud = sla_risk = 0
    top_category = "-"
    urgent_percent = 0
else:
    total = len(all_tickets)
    urgent = len(all_tickets[all_tickets["priority"] == "Urgent"])
    fraud = len(all_tickets[all_tickets["category"] == "Fraud concern"])
    sla_risk = len(all_tickets[all_tickets["priority"].isin(["Urgent", "High"])])
    top_category = all_tickets["category"].value_counts().idxmax()
    urgent_percent = round((urgent / total) * 100) if total else 0

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    kpi_card("kpi-blue", "Total tickets", total, "Submitted in ResolveIQ")
with k2:
    kpi_card("kpi-red", "Urgent", urgent, f"{urgent_percent}% need 1-hour SLA")
with k3:
    kpi_card("kpi-purple", "Fraud concern", fraud, "Highest risk queue")
with k4:
    kpi_card("kpi-gold", "SLA at risk", sla_risk, "Urgent + High priority")
with k5:
    kpi_card("kpi-teal", "Top category", top_category, "Most frequent issue")

st.markdown("<br>", unsafe_allow_html=True)

# Main layout: left work area, right recent tickets
left, right = st.columns([2.25, 1])

with left:
    if "message_text" not in st.session_state:
        st.session_state.message_text = ""

    st.subheader("Triage a customer ticket")

   
    message = st.text_area(
        "Customer message",
        key="message_text",
        height=135,
        placeholder="Type or paste a synthetic banking customer message...",
    )

    priority_colours = {
        "Urgent": "#B42318",
        "High": "#B54708",
        "Normal": "#1D659C",
        "Low": "#067647",
    }

    if st.button("Run triage", type="primary", use_container_width=True):
        if message.strip():
            if method == "Gemini AI":
                with st.spinner("Asking Gemini..."):
                    category = classify_with_llm(message)
            else:
                category = classify_ticket(message)

            rule = TRIAGE_RULES[category]
            save_ticket(
                message,
                category,
                rule["priority"],
                rule["team"],
                rule["sla"],
                rule["response"],
                datetime.now().isoformat(),
            )
            st.success("Ticket saved to database. Refresh KPIs by rerunning if needed.")

            c1, c2, c3, c4 = st.columns(4)
            with c1:
                st.markdown(f'<div class="card"><div class="card-label">Category</div><div class="card-value">{category}</div></div>', unsafe_allow_html=True)
            with c2:
                colour = priority_colours.get(rule["priority"], "#0B2C4A")
                card_class = "urgent-card" if rule["priority"] == "Urgent" else "card"
                urgent_text = "Immediate action" if rule["priority"] == "Urgent" else "Standard handling"
                st.markdown(
                    f'<div class="{card_class}"><div class="card-label">Priority</div>'
                    f'<div class="card-value" style="color:{colour}">{rule["priority"]}</div>'
                    f'<div style="font-weight:700;color:{colour}">{urgent_text}</div></div>',
                    unsafe_allow_html=True,
                )
            with c3:
                st.markdown(f'<div class="card"><div class="card-label">Team</div><div class="card-value">{rule["team"]}</div></div>', unsafe_allow_html=True)
            with c4:
                st.markdown(f'<div class="card"><div class="card-label">SLA</div><div class="card-value">{rule["sla"]}</div></div>', unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="draft-card">
                    <strong>Draft first response — human approval required</strong><br><br>
                    {rule["response"]}
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.warning("Please enter a customer message first.")

    st.markdown("---")
    st.subheader("Manager analytics")
    if all_tickets.empty:
        st.info("No tickets yet. Run triage to generate analytics.")
    else:
        category_data = (
            all_tickets["category"]
            .value_counts()
            .rename_axis("Category")
            .reset_index(name="Tickets")
        )
        priority_data = (
            all_tickets["priority"]
            .value_counts()
            .rename_axis("Priority")
            .reset_index(name="Tickets")
        )

        category_chart = (
            alt.Chart(category_data)
            .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5, size=42)
            .encode(
                x=alt.X("Category:N", sort="-y", axis=alt.Axis(labelAngle=-25, title=None)),
                y=alt.Y("Tickets:Q", title="Tickets"),
                color=alt.Color(
                    "Category:N",
                    scale=alt.Scale(
                        domain=["Fraud concern", "Cards", "Loans", "Accounts", "Personal info", "General"],
                        range=["#B42318", "#1D659C", "#2E7DA6", "#5B8DB8", "#98A2B3", "#D0D5DD"],
                    ),
                    legend=None,
                ),
                tooltip=["Category", "Tickets"],
            )
            .properties(height=260, background="white")
            .configure_axis(labelColor="#102A43", titleColor="#102A43", gridColor="#E3EAF2")
        )

        priority_chart = (
            alt.Chart(priority_data)
            .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5, size=42)
            .encode(
                x=alt.X("Priority:N", sort=["Urgent", "High", "Normal", "Low"], axis=alt.Axis(labelAngle=0, title=None)),
                y=alt.Y("Tickets:Q", title="Tickets"),
                color=alt.Color(
                    "Priority:N",
                    scale=alt.Scale(
                        domain=["Urgent", "High", "Normal", "Low"],
                        range=["#B42318", "#B54708", "#1D659C", "#067647"],
                    ),
                    legend=None,
                ),
                tooltip=["Priority", "Tickets"],
            )
            .properties(height=260, background="white")
            .configure_axis(labelColor="#102A43", titleColor="#102A43", gridColor="#E3EAF2")
        )

        chart1, chart2 = st.columns(2)
        with chart1:
            st.write("**Tickets by category**")
            st.altair_chart(category_chart, use_container_width=True, theme=None)
        with chart2:
            st.write("**Tickets by priority**")
            st.altair_chart(priority_chart, use_container_width=True, theme=None)

        st.write("**BFSI routing board — tickets by team**")
        team_colours = {
            "Fraud team": "#B42318",
            "Card services team": "#1D659C",
            "Lending support team": "#2E7DA6",
            "Digital banking support team": "#067647",
            "Account services team": "#6941C6",
            "General support team": "#667085",
        }
        team_counts = all_tickets["team"].value_counts()
        urgent_counts = all_tickets.loc[all_tickets["priority"] == "Urgent", "team"].value_counts()
        team_columns = st.columns(3)

        for index, (team, count) in enumerate(team_counts.items()):
            colour = team_colours.get(team, "#0B2C4A")
            urgent_for_team = urgent_counts.get(team, 0)
            with team_columns[index % 3]:
                st.markdown(
                    f"""
                    <div class="team-card" style="
                        background: white;
                        color: #17202B;
                        border: 1px solid #D0D5DD;
                        border-left: 6px solid {colour};
                        border-radius: 14px;
                        padding: 15px 17px;
                        margin-bottom: 14px;
                        min-height: 104px;
                        box-shadow: 0 4px 14px rgba(16,42,67,0.06);
                    ">
                        <div style="font-size:13px;font-weight:800;text-transform:uppercase;color:#475467;">
                            {escape(team)}
                        </div>
                        <div style="color:#17202B;font-size:30px;font-weight:900;margin-top:8px;line-height:1;">
                            {count}
                        </div>
                        <div style="color:#667085;font-size:13px;margin-top:8px;">
                            tickets · {urgent_for_team} urgent
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

with right:
    st.subheader("Recent tickets")
    st.caption("Urgent tickets are highlighted in red.")

    if recent.empty:
        st.write("No tickets saved yet.")
    else:
        for _, row in recent.iterrows():
            priority = row["priority"]
            if priority == "Urgent":
                item_class = "ticket-item ticket-urgent"
                pill_class = "pill-urgent"
                urgent_label = "URGENT · 1 HOUR SLA"
            elif priority == "High":
                item_class = "ticket-item ticket-high"
                pill_class = "pill-high"
                urgent_label = "HIGH PRIORITY"
            elif priority == "Low":
                item_class = "ticket-item"
                pill_class = "pill-low"
                urgent_label = priority.upper()
            else:
                item_class = "ticket-item"
                pill_class = "pill-normal"
                urgent_label = priority.upper()

            st.markdown(
                f"""
                <div class="{item_class}">
                    <span class="pill {pill_class}">{urgent_label}</span>
                    <span class="pill pill-category">{row["category"]}</span>
                    <div style="margin-top:8px;font-weight:700;color:#102A43;">#{int(row["id"])} · {row["message"]}</div>
                    <div style="margin-top:6px;color:#486581;font-size:13px;">
                        {row["team"]} · SLA {row["sla"]}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
