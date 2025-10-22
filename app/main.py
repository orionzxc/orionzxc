from fastapi import FastAPI
import json
import os
from typing import Optional

app = FastAPI()

json_path = os.path.join(os.path.dirname(__file__), 'students.json')

def json_to_dict_list(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return json.load(file)
    except Exception as e:
        print(f"Ошибка загрузки файла: {e}")
        return []

@app.get("/")
def read_root():
    return {"message": "Student API is working!"}

@app.get("/")
def home_page():
    return {"message": "API для студентов работает!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/students")
def get_all_students(course: Optional[int] = None):
    students = json_to_dict_list(json_path)
    if course is None:
        return students
    else:
        return_list = []
        for student in students:
            if student["course"] == course:
                return_list.append(student)
        return return_list

@app.get("/students/{course}")
def get_all_students_course(course: int, major: Optional[str] = None, enrollment_year: Optional[int] = None):
    students = json_to_dict_list(json_path)
    filtered_students = []
    for student in students:
        if student["course"] == course:
            filtered_students.append(student)

    if major:
        filtered_students = [student for student in filtered_students if student['major'].lower() == major.lower()]

    if enrollment_year:
        filtered_students = [student for student in filtered_students if student['enrollment_year'] == enrollment_year]

    return filtered_students