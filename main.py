import csv

def main():
    print("ResolveIQ — AI-Assisted BFSI Ticket Triage")
    with open("data/sample_tickets.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row["ticket_id"], "-", row["message"])


if __name__ == "__main__":
    main()