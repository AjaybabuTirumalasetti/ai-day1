from fastapi import FastAPI
from pydantic import BaseModel
import requests

app= FastAPI()

@app.get("/todo")
def todo():
    r=requests.get("https://jsonplaceholder.typicode.com/todos/1")
    data =r.json()
    return {"id":data["id"],"title":data["title"]}

class Person(BaseModel):
    name: str

@app.post("/greet")
def greet(p:Person):
    return {"message":f"Hello {p.name}!"}
