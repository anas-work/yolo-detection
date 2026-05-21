import requests

url = "http://localhost:8000/detect"

with open("test.jpg", "rb") as image_file:
    response = requests.post(url, files={"file": image_file}, timeout=120)

response.raise_for_status()

with open("output.jpg", "wb") as f:
    f.write(response.content)

print("Saved output.jpg")
