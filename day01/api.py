import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url=url)

print(response.json())

print(response.status_code)
