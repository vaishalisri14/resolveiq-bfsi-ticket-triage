import sqlite3

def check_previous_tickets(category, limit=5):
    conn = sqlite3.connect("data/resolveiq.db")
    cursor = conn.execute(
        "SELECT id, message, priority, team, created_at FROM submitted_tickets WHERE category = ? ORDER BY id DESC LIMIT ?",
        (category, limit),
    )
    rows = cursor.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    print(check_previous_tickets("Cards"))