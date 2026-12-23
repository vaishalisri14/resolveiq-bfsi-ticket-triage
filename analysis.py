import pandas as pd

df = pd.read_csv("data/triaged_tickets.csv")

print(df.head(5))
print(df.shape)
print(df.columns)

print("Tickets by category:")
print(df["category"].value_counts())
print("Tickets by priority:")
print(df["priority"].value_counts())
print("Tickets by team:")
print(df["team"].value_counts())

print("Urgent tickets:")
urgent = df[df["priority"] == "Urgent"]
print(urgent[["ticket_id", "category", "team"]])


