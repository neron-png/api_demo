import requests

response = requests.get("http://127.0.0.1:8000/add", params={"a": 2, "b": 5})
print(response.json())

response = requests.post(
    "http://127.0.0.1:8000/write",
    json={"filename": "hello.txt", "contents": "Hello from the transmitter!"},
)
print(response.json())
