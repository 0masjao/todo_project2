from fastapi import FastAPI, Depends, Header, HTTPException

from app.services import (
    get_tasks,
    create_task,
    create_token,
    verify_token
)

from app.schemas import TaskCreate, TaskResponse
from app.db import create_tables

app = FastAPI()


# проверка токена
def check_token(authorization: str = Header(...)):
    if not verify_token(authorization):
        raise HTTPException(status_code=401, detail="Invalid token")


# логин (получение токена)
@app.post("/login")
def login(user_id: int):
    token = create_token(user_id)
    return {"token": token}


# получить все задачи
@app.get("/todos", response_model=list[TaskResponse])
def read_all(dep=Depends(check_token)):
    return get_tasks()


# создать задачу
@app.post("/todos", response_model=TaskResponse)
def create(task: TaskCreate, dep=Depends(check_token)):
    return create_task(task.task)


# обновить статус задачи
@app.patch("/todos/{task_id}")
def update(task_id: int, status: bool, dep=Depends(check_token)):
    from app.operations import update_task  # оставляем raw SQL
    update_task(task_id, status)
    return {"message": "Task updated"}


# удалить задачу
@app.delete("/todos/{task_id}")
def delete(task_id: int, dep=Depends(check_token)):
    from app.operations import delete_task  # raw SQL
    delete_task(task_id)
    return {"message": "Task deleted"}


# запуск при старте
@app.on_event("startup")
def startup():
    create_tables()