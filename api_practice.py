import requests

url = "https://api.github.com/repos/vaishalisri14/resolveiq-bfsi-ticket-triage"

try:
    response = requests.get(url,timeout=10)

    print(response.status_code)

    if response.status_code == 200:
        data = response.json()
        print(data["name"])
        print(data["description"])
        print(data["stargazers_count"])
        print(data["updated_at"])
    else:
        print("Request failed with status code:", response.status_code)

except requests.exceptions.RequestException as error:
    print("Could not reach the API:", error)

