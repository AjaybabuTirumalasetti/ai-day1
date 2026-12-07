jobs=[{"title":"AI Engineer", "remote":True},{"title":"AI Engineer2", "remote":False}]

remote_jobs=[j for j in jobs if j["remote"]]
print("remote jobs=",remote_jobs)

non_remote_jobs=[j for j in jobs if not j["remote"]]
print("Non remote jobs=",non_remote_jobs)

def greet_two(name1,name2):
    return f"Hello {name1} and {name2}"
print(greet_two("Aj","Ravi"))

#---------API call--------------
import requests

r=requests.get("https://jsonplaceholder.typicode.com/todos/1")
print(r.status_code)
data=r.json()
print(data["id"])
print(data["title"])
print(data["completed"])
# print(data["setup"])
# print(data["punchline"])
# print(data["type"])

#---------ENV load---------------
from dotenv import load_dotenv
import os

load_dotenv();
print(os.getenv("MY_KEY"))