import requests
import time

url = (
    "https://huggingface.co/api/models/"
    "sentence-transformers/all-MiniLM-L6-v2/"
    "tree/main/additional_chat_templates"
)

print("Testing Hugging Face through Python requests...")

start = time.time()

try:
    response = requests.get(
        url,
        timeout=(10, 45)
    )

    print("Status:", response.status_code)
    print("Time:", round(time.time() - start, 2), "seconds")
    print("Response:", response.text[:500])

except requests.exceptions.RequestException as error:
    print("Request failed:", repr(error))
    print("Time:", round(time.time() - start, 2), "seconds")
