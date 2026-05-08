import requests

url = "https://api.github.com/repos/python/cpython"
response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.json()
print(data["name"], data["stargazers_count"])