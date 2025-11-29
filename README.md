# Simple Task API

A simple RESTful API built with FastAPI for managing tasks. This project demonstrates basic CRUD operations and FastAPI features.

## Features

- ✅ Create, Read, Update, and Delete tasks
- ✅ Filter tasks by completion status
- ✅ Automatic API documentation (Swagger UI)
- ✅ Data validation with Pydantic
- ✅ In-memory storage

## Requirements

- Python 3.7+
- FastAPI (web framework)
- Uvicorn (ASGI server)
- Pydantic (data validation)

## Installation

1. Clone this repository or download the files

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

Start the development server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## API Endpoints

### GET /
Welcome message and basic info

### GET /tasks
Get all tasks
- Query parameter: `completed` (optional) - Filter by completion status

**Example:**
```bash
curl http://127.0.0.1:8000/tasks
curl http://127.0.0.1:8000/tasks?completed=true
```

### GET /tasks/{task_id}
Get a specific task by ID

**Example:**
```bash
curl http://127.0.0.1:8000/tasks/1
```

### POST /tasks
Create a new task

**Example:**
```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn FastAPI", "description": "Complete the tutorial", "completed": false}'
```

### PUT /tasks/{task_id}
Update an existing task

**Example:**
```bash
curl -X PUT http://127.0.0.1:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn FastAPI", "description": "Completed!", "completed": true}'
```

### DELETE /tasks/{task_id}
Delete a task

**Example:**
```bash
curl -X DELETE http://127.0.0.1:8000/tasks/1
```

## Project Structure

```
.
├── main.py           # Main application file
├── requirements.txt  # Project dependencies
└── README.md        # This file
```

## Task Model

```json
{
  "id": 1,
  "title": "Task title",
  "description": "Task description",
  "completed": false
}
```

## Future Enhancements

- Add database integration (PostgreSQL, MongoDB)
- Implement authentication and authorization
- Add task categories and tags
- Include due dates and priorities
- Add unit tests

## License

This project is open source and available for educational purposes.