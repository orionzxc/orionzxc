from fastapi import FastAPI
from typing import Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import json_to_dict_list

import os

script_dir = os.path.dirname(os.path.abspath(__file__))
path_to_json = os.path.join(script_dir, 'students.json')

app = FastAPI()

@app.get("/students")
def get_all_students(course: Optional[int] = None):
    students = json_to_dict_list(path_to_json)
    if course is None:
        return students
    else:
        return_list = []
        for student in students:
            if student["course"] == course:
                return_list.append(student)
        return return_list

@app.get("/")
def home_page():
    return {"message": "удалите питон"}

@app.get("/students/{course}")
def get_all_students_course(course: int, major: Optional[str] = None, enrollment_year: Optional[int] = 2018):
    students = json_to_dict_list(path_to_json)
    filtered_students = []
    for student in students:
        if student["course"] == course:
            filtered_students.append(student)

    if major:
        filtered_students = [student for student in filtered_students if student['major'].lower() == major.lower()]

    if enrollment_year:
        filtered_students = [student for student in filtered_students if student['enrollment_year'] == enrollment_year]

    return filtered_students

@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/")
def home_page():
    return {"message": "API для студентов работает. а нет, не работает"}