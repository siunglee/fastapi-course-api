from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

FILE_PATH = "courses.json"


class Subject(BaseModel):
    subject: str
    year: str
    term: str
    score: str


def read_data():
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def write_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


@app.get("/courses")
def show_courses():
    return read_data()


@app.post("/courses")
def insert_course(course: Subject):
    data = read_data()

    data.append(course.dict())

    write_data(data)

    return {
        "message": "과목 정보 저장 완료",
        "new_course": course
    }