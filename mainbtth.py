from typing import Optional

from fastapi import FastAPI, Path
from pydantic import BaseModel

app = FastAPI(
    title="Course Management API",
    description="API quản lý khóa học",
    version="1.0.0"
)

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

class Course(BaseModel):
    name: str
    category: str
    price: float
    mode: str

@app.get("/courses")
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def search_courses(
    mode: Optional[str] = None,
    category: Optional[str] = None
):
    result = courses

    if mode:
        result = [
            course for course in result
            if course["mode"].lower() == mode.lower()
        ]

    if category:
        result = [
            course for course in result
            if course["category"].lower() == category.lower()
        ]

    return {
        "message": "Lọc khóa học thành công",
        "data": result
    }

@app.get("/courses/{course_id}")
def get_course(
    course_id: int = Path(..., ge=1, description="ID khóa học")
):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }

    return {
        "message": "Không tìm thấy khóa học"
    }

@app.post("/courses")
def create_course(course: Course):
    new_course = {
        "id": len(courses) + 1,
        "name": course.name,
        "category": course.category,
        "price": course.price,
        "mode": course.mode
    }

    courses.append(new_course)

    return {
        "message": "Thêm khóa học thành công",
        "data": new_course
    }