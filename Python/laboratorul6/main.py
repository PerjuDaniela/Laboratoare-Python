from fastapi import FastAPI, HTTPException
from typing import Optional

from models import Task

from database import (
    init_db,
    add_task,
    get_all_tasks,
    get_task_by_id,
    update_task,
    complete_task,
    delete_task,
    search_tasks,
    get_statistics
)


# Crearea aplicației
app = FastAPI()


# Inițializarea bazei de date
init_db()


# Endpoint principal
@app.get("/")
def home():

    return {
        "message": "Welcome to Task Management API",
        "version": "1.0"
    }


# Obținerea tuturor sarcinilor
@app.get("/tasks")
def get_tasks(completed: Optional[bool] = None):

    return get_all_tasks(completed)


# Obținerea unei sarcini după ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    task = get_task_by_id(task_id)

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Sarcina nu a fost găsită."
        )

    return task


# Crearea unei sarcini
@app.post("/tasks", status_code=201)
def create_task(task: Task):

    return add_task(task)


# Actualizarea completă a sarcinii
@app.put("/tasks/{task_id}")
def update_task_endpoint(task_id: int, task: Task):

    existing_task = get_task_by_id(task_id)

    if not existing_task:

        raise HTTPException(
            status_code=404,
            detail="Sarcina nu există."
        )

    return update_task(task_id, task)


# Marcarea sarcinii ca finalizată
@app.patch("/tasks/{task_id}/complete")
def complete_task_endpoint(task_id: int):

    task = get_task_by_id(task_id)

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Sarcina nu există."
        )

    return complete_task(task_id)


# Ștergerea sarcinii
@app.delete("/tasks/{task_id}")
def delete_task_endpoint(task_id: int):

    task = get_task_by_id(task_id)

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Sarcina nu există."
        )

    delete_task(task_id)

    return {
        "message": "Sarcina a fost ștearsă cu succes."
    }


# Căutarea sarcinilor
@app.get("/tasks/search")
def search_tasks_endpoint(
    keyword: Optional[str] = None,
    priority: Optional[str] = None
):

    return search_tasks(keyword, priority)


# Statistici
@app.get("/tasks/stats")
def statistics():

    return get_statistics()