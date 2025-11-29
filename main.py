from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Simple Task API", version="1.0.0")

# Pydantic model for request/response
# Data Validation
# Validates incoming data and ensures it matches the expected types. If someone sends invalid data, FastAPI returns a clear error message.
class Task(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False

# In-memory storage
tasks = []
next_id = 1

@app.get("/")
def read_root():
    """Welcome endpoint"""
    return {"message": "Welcome to the Task API!", "endpoints": "/docs for API documentation"}

@app.get("/tasks")
def get_tasks(completed: Optional[bool] = None):
    """Get all tasks, optionally filter by completion status"""
    if completed is None:
        return {"tasks": tasks}
    filtered = [t for t in tasks if t["completed"] == completed]
    return {"tasks": filtered}

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    """Get a specific task by ID"""
    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks", status_code=201)
def create_task(task: Task):
    """Create a new task"""
    global next_id
    task_dict = task.model_dump()
    task_dict["id"] = next_id
    next_id += 1
    tasks.append(task_dict)
    return task_dict

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    """Update an existing task"""
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            task_dict = task.model_dump()
            task_dict["id"] = task_id
            tasks[i] = task_dict
            return task_dict
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Delete a task"""
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            tasks.pop(i)
            return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail="Task not found")

# Run with: uvicorn main:app --reload