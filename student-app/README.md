# Student Management System – Angular Frontend

An Angular application for managing student records, backed by a Python FastAPI REST API that stores data in a flat JSON file.

## Features

- **List** all students in a table
- **Add** a new student (name, email, grade, phone, address)
- **Edit** an existing student
- **Delete** a student

## Project Structure

```
student-app/
├── src/app/
│   ├── components/
│   │   ├── student-list/   # Displays all students with edit/delete actions
│   │   └── student-form/   # Add / Edit student form (reactive forms)
│   ├── models/
│   │   └── student.ts      # Student TypeScript interface
│   ├── services/
│   │   └── student.ts      # HTTP service wrapping the Python API
│   ├── app.routes.ts        # Client-side routing
│   └── app.config.ts        # Angular application configuration
└── proxy.conf.json          # Dev-server proxy → FastAPI backend
```

## Prerequisites

- Node.js ≥ 18
- Python 3.10+

## Quick Start

### 1. Start the Python API

```bash
cd ../src
pip install -r ../requirements.txt
uvicorn app:app --reload
# API available at http://localhost:8000
```

### 2. Start the Angular Dev Server

```bash
cd student-app
npm install
ng serve --proxy-config proxy.conf.json
# App available at http://localhost:4200
```

## API Endpoints (Python FastAPI)

| Method | Endpoint              | Description          |
|--------|-----------------------|----------------------|
| GET    | /students             | List all students    |
| GET    | /students/{id}        | Get a student by ID  |
| POST   | /students             | Create a student     |
| PUT    | /students/{id}        | Update a student     |
| DELETE | /students/{id}        | Delete a student     |

Student data is persisted in `src/students.json` (created automatically on first write).
