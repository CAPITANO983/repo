import requests

url = "http://localhost:1234/v1/chat/completions"

payload = {
    "model": "google/gemma-4-e4b",
    "messages": [
        {
            "role": "user",
            "content": "Write a polite reply to a professor who reminded me to submit an assignment."
        }
    ],
    "temperature": 0.7,
    "max_tokens": 150,
    "stream": False
}

try:
    response = requests.post(
        url,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    print("\nGemma AI Response:\n")
    print(result["choices"][0]["message"]["content"])

except requests.exceptions.ConnectionError:
    print("Could not connect. Check whether LM Studio server is running.")

except requests.exceptions.HTTPError:
    print("Server error:", response.status_code)
    print(response.text)

except Exception as e:
    print("Error:", e)