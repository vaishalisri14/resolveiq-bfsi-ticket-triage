import sqlite3
import pandas as pd

def extract():
    conn = sqlite3.connect("data/resolveiq.db")
    df = pd.read_sql("""SELECT id, message, category, priority, team, sla, created_at from submitted_tickets 
          order by id desc""",con=conn)
    conn.close()
    return df

def transform(df):
    df["message"] = df["message"].str.strip()
    df["is_urgent"] = df["priority"] == "Urgent"
    df["submitted_date"] = pd.to_datetime(df["created_at"]).dt.date
    return df

def load(df):
    df.to_csv("data/submitted_tickets_export.csv", index=False)
    print(len(df))

def main():
    df = extract()
    df = transform(df)
    load(df)
    print(df["category"].value_counts())


if __name__ == "__main__":
    main()
