from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional, Literal

app = FastAPI(
    title="Task Manager API",
        description="Evaluation finale LOG3550",
            version="1.0.0",
            )

            # Amelioration personnelle : champ "priority" valide (low / medium / high),
            # pris en charge dans la creation, la modification et les reponses.
            Priority = Literal["low", "medium", "high"]


            class TaskCreate(BaseModel):
                title: str = Field(..., min_length=1, max_length=100)
                    description: Optional[str] = Field(default=None, max_length=500)
                        completed: bool = False
                            priority: Priority = "medium"


                            class Task(TaskCreate):
                                id: int


                                tasks: list[Task] = []


                                @app.get("/", tags=["Accueil"])
                                def home():
                                    return {"message": "Bienvenue sur Task Manager API"}


                                    @app.get("/student", tags=["Etudiant"])
                                    def student_information():
                                        return {
                                                "name": "Toussaint Pyram",
                                                        "student_code": "TOUP9510020",
                                                            }


                                                            def find_task(task_id: int) -> Optional[Task]:
                                                                for task in tasks:
                                                                        if task.id == task_id:
                                                                                    return task
                                                                                        return None


                                                                                        # NOTE : les routes fixes (/tasks/completed, /tasks/pending, /tasks/search)
                                                                                        # doivent etre declarees AVANT /tasks/{task_id} pour ne pas etre capturees
                                                                                        # par le parametre dynamique task_id.

                                                                                        @app.get("/tasks/completed", response_model=list[Task], tags=["Tasks"])
                                                                                        def list_completed_tasks():
                                                                                            return [task for task in tasks if task.completed]


                                                                                            @app.get("/tasks/pending", response_model=list[Task], tags=["Tasks"])
                                                                                            def list_pending_tasks():
                                                                                                return [task for task in tasks if not task.completed]


                                                                                                @app.get("/tasks", response_model=list[Task], tags=["Tasks"])
                                                                                                def list_tasks():
                                                                                                    return tasks


                                                                                                    @app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
                                                                                                    def get_task(task_id: int):
                                                                                                        task = find_task(task_id)
                                                                                                            if task is None:
                                                                                                                    raise HTTPException(
                                                                                                                                status_code=status.HTTP_404_NOT_FOUND,
                                                                                                                                            detail="Tache introuvable",
                                                                                                                                                    )
                                                                                                                                                        return task


                                                                                                                                                        @app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
                                                                                                                                                        def create_task(task_data: TaskCreate):
                                                                                                                                                            new_id = (max([task.id for task in tasks], default=0)) + 1
                                                                                                                                                                task = Task(id=new_id, **task_data.model_dump())
                                                                                                                                                                    tasks.append(task)
                                                                                                                                                                        return task


                                                                                                                                                                        @app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
                                                                                                                                                                        def update_task(task_id: int, task_data: TaskCreate):
                                                                                                                                                                            task = find_task(task_id)
                                                                                                                                                                                if task is None:
                                                                                                                                                                                        raise HTTPException(
                                                                                                                                                                                                    status_code=status.HTTP_404_NOT_FOUND,
                                                                                                                                                                                                                detail="Tache introuvable",
                                                                                                                                                                                                                        )
                                                                                                                                                                                                                            task.title = task_data.title
                                                                                                                                                                                                                                task.description = task_data.description
                                                                                                                                                                                                                                    task.completed = task_data.completed
                                                                                                                                                                                                                                        task.priority = task_data.priority
                                                                                                                                                                                                                                            return task


                                                                                                                                                                                                                                            @app.delete("/tasks/{task_id}", tags=["Tasks"])
                                                                                                                                                                                                                                            def delete_task(task_id: int):
                                                                                                                                                                                                                                                task = find_task(task_id)
                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                    if task is None:
                                                                                                                                                                                                                                                            raise HTTPException(
                                                                                                                                                                                                                                                                        status_code=status.HTTP_404_NOT_FOUND,
                                                                                                                                                                                                                                                                                    detail="Tache introuvable",
                                                                                                                                                                                                                                                                                            )
                                                                                                                                                                                                                                                                                                tasks.remove(task)
                                                                                                                                                                                                                                                                                                    return {
                                                                                                                                                                                                                                                                                                            "message": "Tache supprimee avec succes",
                                                                                                                                                                                                                                                                                                                    "deleted_task": task,
                                                                                                                                                                                                                                                                                                                        }

