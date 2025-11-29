from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import shutil
import os

app = FastAPI(title="LMS MVP API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload/file/{course_id}")
async def upload_file(course_id: int, file: UploadFile = File(...), role: str = "student"):

    file_location = f"{UPLOAD_DIR}/{course_id}_{file.filename}"

    with open(file_location, "wb+") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"info": f"file '{file.filename}' saved at '{file_location}'"}


@app.get("/courses/")
def get_courses():
    return [
        {"id": 1, "title": "Основы Python", "teacher": "Иванов И.И."},
        {"id": 2, "title": "Веб-дизайн", "teacher": "Петрова А.С."}
    ]