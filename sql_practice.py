import sqlite3
import pandas as pd

df = pd.read_csv("data/triaged_tickets.csv")

conn = sqlite3.connect("data/resolveiq.db")

df.to_sql("tickets", conn, if_exists="replace", index=False)

print("Tickets loaded into database")

result = pd.read_sql("""SELECT category, COUNT(*) AS count FROM tickets GROUP BY category""", con=conn)
print(result)

print("Urgent tickets (SQL):")
urgent_results = pd.read_sql("""select ticket_id,category,team from tickets where priority = 'Urgent'""", con=conn)
print(urgent_results)

print("Tickets by team (SQL):")
team_results = pd.read_sql("""SELECT team, COUNT(*) AS count FROM tickets GROUP BY team""", con=conn)
print(team_results)


conn.close()