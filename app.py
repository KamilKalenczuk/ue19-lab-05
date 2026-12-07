import requests

URL = input("URL : ")

response = requests.get(URL, timeout=10)
response.raise_for_status()
data = response.json()

if data["type"] == "single":
    print(data["joke"])
else:
    print(data["setup"])
    print(data["delivery"])