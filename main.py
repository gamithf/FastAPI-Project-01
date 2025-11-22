from fastapi import FastAPI, HTTPException
from typing import List, Optional
from enum import IntEnum
from pydantic import BaseModel, Field

api = FastAPI()

# root endpoint
@api.get("/")
def index():
    return {"message": "Hello from FastAPI Project 01!"}

# Todo models
class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3

# Pydantic models for Todo items
class TodoBase(BaseModel):
    todo_name: str = Field(..., min_length=1, max_length=100, description="Name of the todo item")
    todo_description: str = Field(..., max_length=300, description="Description of the todo item")
    priority: Priority = Field(default=Priority.LOW, description="Priority level of the todo item")

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    todo_id: int = Field(..., description="Unique identifier for the todo item")
###

# mock data for demonstration purposes
all_todos = [
    Todo(todo_id=1, todo_name="Buy groceries", todo_description="Milk, Bread, Eggs", priority=Priority.MEDIUM),
    Todo(todo_id=2, todo_name="Read book", todo_description="Finish reading '1984'", priority=Priority.LOW),
    Todo(todo_id=3, todo_name="Workout", todo_description="Go for a 30-minute run", priority=Priority.HIGH),
    Todo(todo_id=4, todo_name="Call mom", todo_description="Check in with mom", priority=Priority.MEDIUM),
]

@api.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@api.get("/todos", response_model=List[Todo])
def list_todos():
    return all_todos

@api.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    new_todo_id = max(todo.todo_id for todo in all_todos) + 1
    new_todo = Todo(todo_id=new_todo_id, todo_name=todo.todo_name, todo_description=todo.todo_description, priority=todo.priority)
    all_todos.append(new_todo)
    return new_todo