import os
import requests
from dotenv import load_dotenv
from agent_tools import check_previous_tickets

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key,
}

TOOL_DECLARATION = {
    "name": "check_previous_tickets",
    "description": "Check previous submitted tickets in the same category before triaging a new ticket.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "category": {
                "type": "STRING",
                "enum": ["Fraud concern", "Cards", "Loans", "Accounts", "Personal info", "General"]
            }
        },
        "required": ["category"],
    },
}

def ask_gemini(message):
    prompt = f"""You are the ResolveIQ BFSI ticket triage assistant.
    Before triaging this new ticket, check previous submitted tickets in the same category using the available tool.

    New ticket: {message}"""

    payload = {
        "contents": [
            {"role": "user", "parts": [{"text": prompt}]}
        ],
        "tools": [
            {"functionDeclarations": [TOOL_DECLARATION]}
        ],
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    print(response.status_code)
    data = response.json()
    parts = data["candidates"][0]["content"]["parts"]
    function_call = parts[0].get("functionCall")
    print(function_call)
    if function_call and function_call["name"] == "check_previous_tickets":
        category = function_call["args"]["category"]
        print("Python executing tool for category:", category)
        result = check_previous_tickets(category)
        print("Tool result:", result)
        followup_payload = {
            "contents": [
                {"role": "user", "parts": [{"text": prompt}]},
                {"role": "model", "parts": parts},
                {
                    "role": "user",
                    "parts": [
                        {
                            "functionResponse": {
                                "id": function_call["id"],
                                "name": function_call["name"],
                                "response": {"result": str(result)},
                            }
                        }
                    ],
                },
            ],
            "tools": [
                {"functionDeclarations": [TOOL_DECLARATION]}
            ],
        }
        print("Follow-up payload ready")
        final_response = requests.post(url, headers=headers, json=followup_payload, timeout=30)
        print(final_response.status_code)
        final_data = final_response.json()
        print(final_data["candidates"][0]["content"]["parts"])
    return data


if __name__ == "__main__":
    ask_gemini("The ATM kept my card and the screen went blank")