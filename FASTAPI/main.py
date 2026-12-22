from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    email: str
    course: str

@app.get("/")
def greet():
    return "hello world"

@app.post("/students")
def insert_students(std: Student):
    return std
