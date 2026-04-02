"""
High School Management System API

A FastAPI application that allows students to view and sign up for
extracurricular activities at Mergington High School, and provides
full CRUD operations for student records stored in a flat JSON file.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
import json
import uuid
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities, and managing student records")

# Allow requests from the Angular dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# ---------------------------------------------------------------------------
# Flat-file storage for student records
# ---------------------------------------------------------------------------
STUDENTS_FILE = current_dir / "students.json"


def _load_students() -> list:
    if STUDENTS_FILE.exists():
        with open(STUDENTS_FILE, "r") as f:
            return json.load(f)
    return []


def _save_students(students: list) -> None:
    with open(STUDENTS_FILE, "w") as f:
        json.dump(students, f, indent=2)


# ---------------------------------------------------------------------------
# Pydantic models
# ---------------------------------------------------------------------------
class StudentCreate(BaseModel):
    name: str
    email: str
    grade: str
    phone: Optional[str] = ""
    address: Optional[str] = ""


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    grade: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


# ---------------------------------------------------------------------------
# In-memory activity database
# ---------------------------------------------------------------------------
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")
    activity = activities[activity_name]
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


# ---------------------------------------------------------------------------
# Student CRUD endpoints
# ---------------------------------------------------------------------------
@app.get("/students")
def list_students():
    """Return all student records."""
    return _load_students()


@app.get("/students/{student_id}")
def get_student(student_id: str):
    """Return a single student by ID."""
    students = _load_students()
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")


@app.post("/students", status_code=201)
def create_student(student: StudentCreate):
    """Create a new student record."""
    students = _load_students()
    new_student = {"id": str(uuid.uuid4()), **student.model_dump()}
    students.append(new_student)
    _save_students(students)
    return new_student


@app.put("/students/{student_id}")
def update_student(student_id: str, updates: StudentUpdate):
    """Update an existing student record."""
    students = _load_students()
    for student in students:
        if student["id"] == student_id:
            for field, value in updates.model_dump(exclude_none=True).items():
                student[field] = value
            _save_students(students)
            return student
    raise HTTPException(status_code=404, detail="Student not found")


@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: str):
    """Delete a student record."""
    students = _load_students()
    updated = [s for s in students if s["id"] != student_id]
    if len(updated) == len(students):
        raise HTTPException(status_code=404, detail="Student not found")
    _save_students(updated)
    return None
