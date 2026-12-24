import os
import requests
from dotenv import load_dotenv
from main import classify_ticket
import time

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key,
}


def classify_with_llm(message):
    prompt = f"""Classify this banking customer message into exactly one category:
    Fraud concern, Cards, Loans, Accounts, Personal info, General.
    Reply with only the category name, nothing else.

    Message: {message}"""

    payload = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }

    for attempt in range(3):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)
        except requests.exceptions.RequestException:
                return classify_ticket(message)

        if response.status_code == 200:
           break

        if response.status_code == 429:
           time.sleep(10)
           continue

        return classify_ticket(message)
    else:
        return classify_ticket(message)

    data = response.json()
    category = data["candidates"][0]["content"]["parts"][0]["text"].strip()
    
    valid_categories = ["Fraud concern", "Cards", "Loans", "Accounts", "Personal info", "General"]
    if category in valid_categories:
        return category
    return "General"


if __name__ == "__main__":
    print(classify_with_llm("I cannot log in to my account"))
    print(classify_with_llm("I forgot my internet banking password"))
    print(classify_with_llm("I changed my mobile number and need to update it"))