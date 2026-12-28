from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Student Grades")
students = []   # in memory: cleared when the server restarts


class Student(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    mark: float = Field(ge=1, le=100)


def get_grade(mark: float) -> str:
    for limit, grade in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if mark >= limit:
            return grade
    return "E"


@app.get("/")
def home():
    return {"message": "Student Grades API"}


@app.post("/students", status_code=201)            # request body
def add_student(student: Student):
    record = {
        "id": len(students) + 1,
        "name": student.name,
        "mark": student.mark,
        "grade": get_grade(student.mark),
    }
    students.append(record)
    return record


@app.get("/students")                              # query: ?grade=A
def list_students(grade: Optional[str] = None):
    if grade:
        return [s for s in students if s["grade"] == grade.upper()]
    return students


@app.get("/students/{student_id}")                 # path parameter
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")