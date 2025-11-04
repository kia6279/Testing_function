import os
from typing import List, Optional

from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict

# --- Global In-Memory Storage ---
# This list holds the to-do items. Data will be lost when the server restarts.
todos_db = []
# Counter to simulate auto-incrementing IDs
next_id = 1

# --- Pydantic Schemas (Data Validation) ---

class TodoBase(BaseModel):
    text: str
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    # Use Optional for partial updates (PATCH requests)
    text: Optional[str] = None
    completed: Optional[bool] = None

class Todo(TodoBase):
    id: int
    
    # Configuration for Pydantic
    model_config = ConfigDict(from_attributes=True) 

# --- FastAPI Application ---
app = FastAPI(title="In-Memory To-Do List API")

# --- Routes (CRUD Operations) ---

@app.post("/todo", response_model=Todo, status_code=status.HTTP_201_CREATED)
def post_todo(todo: TodoCreate):
    """Create a new To-Do item and assign it an ID."""
    global next_id
    
    new_todo = Todo(id=next_id, text=todo.text, completed=todo.completed)
    todos_db.append(new_todo)
    
    next_id += 1
    return new_todo
    

@app.get("/todo", response_model=List[Todo])
def get_todo():
    """Retrieve all To-Do items from in-memory storage."""
    return todos_db


@app.patch("/todo/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo: TodoUpdate):
    """Update an existing To-Do item by ID."""
    
    # Find the index of the task to update
    try:
        index = next(i for i, t in enumerate(todos_db) if t.id == todo_id)
    except StopIteration:
        raise HTTPException(status_code=404, detail=f"Todo with ID {todo_id} not found")

    # Retrieve the existing task
    existing_todo = todos_db[index]

    # Apply updates only if the field is provided in the request body
    if todo.text is not None:
        existing_todo.text = todo.text
    if todo.completed is not None:
        existing_todo.completed = todo.completed
    
    # Replace the item in the list
    todos_db[index] = existing_todo
    
    return existing_todo


@app.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    """Delete a To-Do item by ID."""

    # Find the index of the task to delete
    try:
        index = next(i for i, t in enumerate(todos_db) if t.id == todo_id)
    except StopIteration:
        raise HTTPException(status_code=404, detail=f"Todo with ID {todo_id} not found")
        
    # Remove the item from the list
    todos_db.pop(index)
    
    # Return 204 No Content
    return
