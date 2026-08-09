from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI(title="Task Manager API")

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Titre de la tache")
    description: Optional[str] = Field(None, description="Description facultative")
    completed: bool = Field(False, description="Etat de la tache")

class Task(TaskCreate):
    id: int

tasks: List[Task] = []
next_id: int = 1

def find_task(task_id: int) -> Optional[Task]:
    for task in tasks:
        if task.id == task_id:
            return task
    return None

@app.get("/", tags=["Accueil"])
def read_root():
    return {"message": "Bienvenue sur la Task Manager API"}

@app.get("/student", tags=["Accueil"])
def get_student():
    return {"nom": "Pyram Toussaint", "matricule": "TOUP9510020"}

@app.get("/tasks/completed", response_model=List[Task], tags=["Tasks"])
def get_completed_tasks():
    return [task for task in tasks if task.completed]

@app.get("/tasks/pending", response_model=List[Task], tags=["Tasks"])
def get_pending_tasks():
    return [task for task in tasks if not task.completed]

@app.get("/tasks/search", response_model=List[Task], tags=["Tasks"])
def search_tasks(query: str):
    query_lower = query.lower()
    return [task for task in tasks if query_lower in task.title.lower()]

@app.get("/tasks", response_model=List[Task], tags=["Tasks"])
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def get_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tache introuvable")
    return task

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
def create_task(task_data: TaskCreate):
    global next_id
    new_task = Task(id=next_id, **task_data.model_dump())
    tasks.append(new_task)
    next_id += 1
    return new_task

@app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def update_task(task_id: int, task_data: TaskCreate):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tache introuvable")
    task.title = task_data.title
    task.description = task_data.description
    task.completed = task_data.completed
    return task

@app.delete("/tasks/{task_id}", tags=["Tasks"])
def delete_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tache introuvable")
    tasks.remove(task)
    return {"message": "Tache supprimee avec succes", "deleted_task": task}
