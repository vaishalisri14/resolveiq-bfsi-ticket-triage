import pandas as pd
from main import classify_ticket

df = pd.read_csv('data/eval_tickets.csv')

print(df.head())
print(df.shape)

df["predicted"] = df["message"].apply(classify_ticket)
print(df[["message", "expected_category", "predicted"]].head(10))

df["correct"] = df["predicted"] == df["expected_category"]
accuracy = df["correct"].mean()*100

print("Total tickets:", len(df))
print("Correct:", df["correct"].sum())
print(f"Accuracy: {accuracy:.1f}%")

wrong = df[df["correct"] == False]
print("Wrong predictions:")
print(wrong[["message", "expected_category", "predicted"]].to_string(index=False))

