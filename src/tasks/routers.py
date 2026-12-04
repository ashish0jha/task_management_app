from fastapi import APIRouter, Depends
from src.tasks import controllers
from src.tasks.dtos import Tasks, update_task_schema
from src.utils.db import get_db

task_routes = APIRouter(prefix="/tasks")

@task_routes.post("/create_task")
def create_user_task(tasks:Tasks, db= Depends(get_db)):
    return controllers.create_task(tasks,db)

@task_routes.get("/get_all_tasks")
def get_all_tasks_from_db(db = Depends(get_db)):
    return controllers.get_all_tasks(db)

@task_routes.get("/get_by_id/{task_id}")
def get_task_by_id(task_id:int,db = Depends(get_db)):
    return controllers.get_specific_task(task_id, db)

@task_routes.put("/update_task/{task_id}")
def update_task(task_id:int, data:update_task_schema, db = Depends(get_db)):
    return controllers.update_task(task_id, data, db)