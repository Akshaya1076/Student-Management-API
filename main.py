from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Student Model
class Student(BaseModel):
    std_id: int
    name: str
    dept: str
    year: int
    email: str

# Student Records (outside the class)
students = [
    Student(
        std_id=101,
        name="Arun",
        dept="CSE",
        year=3,
        email="arun@gmail.com"
    ),
    Student(
        std_id=102,
        name="Anandh",
        dept="IT",
        year=3,
        email="anandh@gmail.com"
    ),
    Student(
        std_id=103,
        name="Akshaya",
        dept="IT",
        year=3,
        email="akshaya@gmail.com"
    )
]

# GET API
@app.get("/Student")
def get_students():
    return students
@app.get("/Student/{std_id}")
def get_student(std_id: int):

    for student in students:
        if student.std_id == std_id:
            return student

    return {"message": "Student not found"}
@app.post("/Student")
def add_student(student: Student):

    students.append(student)

    return {
        "message": "Student added successfully",
        "data": student
    }
@app.put("/Student/{std_id}")
def update_student(std_id: int, student: Student):

    for i in range(len(students)):
        if students[i].std_id == std_id:
            students[i] = student
            return {
                "message": "Student updated successfully",
                "data": students[i]
            }

    return {"message": "Student not found"}
@app.delete("/Student/{std_id}")
def delete_student(std_id: int):

    for i in range(len(students)):
        if students[i].std_id == std_id:
            deleted_student = students.pop(i)

            return {
                "message": "Student deleted successfully",
                "data": deleted_student
            }

    return {"message": "Student not found"}