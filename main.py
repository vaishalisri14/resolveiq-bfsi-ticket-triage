import csv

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
            print(row["ticket_id"], "-",row["message"], "-", category)


if __name__ == "__main__":
    main()