import requests
base="https://jokeapi.dev"
path="/joke/Programming?type=twopart"
response=requests.get(base+path)
data=response.json()
print("Setup:",data["setup"])
print("Punchline:",data["delivery"])