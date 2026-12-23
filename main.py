import csv

TRIAGE_RULES = {
    "Fraud concern": {
        "priority": "Urgent", "team": "Fraud team", "sla": "1 hour"
    },
    "Cards": {
        "priority": "Urgent", "team": "Card services team", "sla": "1 hour"
    },
    "Loans": {
        "priority": "Normal", "team": "Lending support team", "sla": "1 business day"
    },
    "Accounts": {
        "priority": "High", "team": "Digital banking support team", "sla": "4 hours"
    },
    "Personal info": {
        "priority": "Low", "team": "Account services team", "sla": "2 business days"
    },
    "General": {
        "priority": "Normal", "team": "General support team", "sla": "1 business day"
    },
}

def classify_ticket(message):
    text = message.lower()
    if "did not make" in text:
        return "Fraud concern"
    elif "card" in text:
        return "Cards"
    elif "loan" in text:
        return "Loans"
    elif "log in" in text or "account" in text:
        return "Accounts"
    elif "address" in text:
        return "Personal info"
    else:
        return "General"


def main():
    print("ResolveIQ — AI-Assisted BFSI Ticket Triage")
    with open("data/sample_tickets.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            category = classify_ticket(row["message"])
            rule = TRIAGE_RULES[category]
            print(row["ticket_id"], "-",row["message"], "-", category,"-",rule["priority"],"-",rule["team"],"-",rule["sla"])


if __name__ == "__main__":
    main()