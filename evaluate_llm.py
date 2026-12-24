import pandas as pd
from llm_classifier import classify_with_llm
import time

df = pd.read_csv('data/eval_tickets.csv')

predictions = []
for message in df["message"]:
    predictions.append(classify_with_llm(message))
    time.sleep(2)

df["predicted"] = predictions

df["predicted"] = df["message"].apply(classify_with_llm)
print(df[["message", "expected_category", "predicted"]].head(10))

df["correct"] = df["predicted"] == df["expected_category"]
accuracy = df["correct"].mean()*100

print("Total tickets:", len(df))
print("Correct:", df["correct"].sum())
print(f"Accuracy: {accuracy:.1f}%")

wrong = df[df["correct"] == False]
print("Wrong predictions:")
print(wrong[["message", "expected_category", "predicted"]].to_string(index=False))

