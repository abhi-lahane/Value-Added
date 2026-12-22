from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pymongo import MongoClient
from bson import ObjectId

class Student(BaseModel):
    name: str 
    course: str
    email : str

app = FastAPI()

connection = MongoClient("mongodb://localhost:27017/")
db = connection["fastapi"]
students_collection = db["students"]

@app.get("/")
def root():
    return "server running" 

@app.get("/db-check")
def dbCheck():
    try:
        connection.admin.command("ping")
        return { "message" : "ok"}
    except Exception as e:
        return { "error" : str(e)}


@app.post("/students")
def insert_students(std : Student):
    student_data = std.model_dump()

    # allStudents = students_collection.find()
    # print("all students : ", allStudents.to_list())
    result = students_collection.insert_one(student_data).inserted_id
    if result is None:
        raise HTTPException(
            status_code=401,
            detail="could not insert student"
        )
    return { "message" : "ok"}


@app.get("/students/{student_id}")
def get_student(student_id: str):
    if not ObjectId.is_valid(student_id):
        return { "error" : "invalid student Id"}

    student = students_collection.find_one({ "_id" : ObjectId(student_id)})

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )

    student["_id"] = str(student["_id"])
    return { "message" : "OK", "data" : student}