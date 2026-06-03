from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

# POST 요청에서 받을 데이터 형식 정의
class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


# JSON 파일 읽기 함수
def read_courses():
    with open("courses.json", "r", encoding="utf-8") as f:
        return json.load(f)


# JSON 파일 저장 함수
def write_courses(data):
    with open("courses.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# GET /courses
@app.get("/courses")
def get_courses():
    return read_courses()


# POST /courses
@app.post("/courses")
def add_course(course: Course):

    # 기존 데이터 읽기
    courses = read_courses()

    # 새 데이터 추가
    courses.append(course.dict())

    # 파일에 저장
    write_courses(courses)

    return {
        "message": "Course added successfully",
        "new_course": course
    }
@app.get("/")
def home():
    return {"message": "Course API Server"}