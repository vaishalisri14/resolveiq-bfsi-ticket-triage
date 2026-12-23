import csv

TRIAGE_RULES = {
    "Fraud concern": {
        "priority": "Urgent", "team": "Fraud team", "sla": "1 hour",
        "response": "We're sorry to hear about this payment. We've flagged it for urgent review by our fraud team, who will contact you within 1 hour. Please do not share your PIN or one-time codes with anyone."
    },
    "Cards": {
        "priority": "Urgent", "team": "Card services team", "sla": "1 hour",
        "response": "We're sorry your card was declined while travelling. Our card services team is checking this urgently and will contact you within 1 hour."
    },
    "Loans": {
        "priority": "Normal", "team": "Lending support team", "sla": "1 business day",
        "response": "Thank you for contacting us about your loan repayment date. Our lending support team will review the available options and reply within 1 business day."
    },
    "Accounts": {
        "priority": "High", "team": "Digital banking support team", "sla": "4 hours",
        "response": "We're sorry you cannot log in to your account. Our digital banking support team will help you restore access and will contact you within 4 hours."
    },
    "Personal info": {
        "priority": "Low", "team": "Account services team", "sla": "2 business days",
        "response": "Thank you for asking to update your address. Our account services team will confirm the next steps within 2 business days."
    },
    "General": {
        "priority": "Normal", "team": "General support team", "sla": "1 business day",
        "response": "Thank you for your message. Our general support team is reviewing it and will reply within 1 business day."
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
    fieldnames = ["ticket_id", "message", "category", "priority", "team", "sla", "response"]
    total = 0
    category_counts = {}
    priority_counts  = {}
    with open("data/sample_tickets.csv", newline="", encoding="utf-8") as file ,open("data/triaged_tickets.csv", "w", newline="", encoding="utf-8") as output_file:
        reader = csv.DictReader(file)
        writer = csv.DictWriter(output_file,fieldnames=fieldnames)
        writer.writeheader()
        for row in reader:
            category = classify_ticket(row["message"])
            rule = TRIAGE_RULES[category]
            writer.writerow({
    "ticket_id": row["ticket_id"],
    "message": row["message"],
    "category": category,
    "priority": rule["priority"],
    "team": rule["team"],
    "sla": rule["sla"],
    "response": rule["response"],
    })
            total += 1
            category_counts[category] = category_counts.get(category, 0) + 1
            priority_counts[rule["priority"]] = priority_counts.get(rule["priority"],0) + 1
            print(row["ticket_id"], "-",row["message"], "-", category,"-",rule["priority"],"-",rule["team"],"-",rule["sla"],"-",
                  rule["response"])

        print ("Total tickets: ",total)

        for name, count in category_counts.items():
            print(" ", name, "-", count)

        for priority, count in priority_counts.items():
            print(" ",priority,"-",count)


if __name__ == "__main__":
    main()