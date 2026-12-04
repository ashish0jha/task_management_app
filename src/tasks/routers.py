from fastapi import APIRouter, Depends, status
from src.tasks import controllers
from src.tasks.dtos import Tasks, update_task_schema
from src.utils.db import get_db

task_routes = APIRouter(prefix="/tasks")

@task_routes.post("/create_task", status_code= status.HTTP_201_CREATED)
def create_user_task(tasks:Tasks, db= Depends(get_db)):
    return controllers.create_task(tasks,db)

@task_routes.get("/get_all_tasks", status_code= status.HTTP_200_OK)
def get_all_tasks_from_db(db = Depends(get_db)):
    return controllers.get_all_tasks(db)

@task_routes.get("/get_by_id/{task_id}", status_code=status.HTTP_200_OK)
def get_task_by_id(task_id:int,db = Depends(get_db)):
    return controllers.get_specific_task(task_id, db)

@task_routes.put("/update_task/{task_id}", status_code=status.HTTP_201_CREATED)
def update_task(task_id:int, data:update_task_schema, db = Depends(get_db)):
    return controllers.update_task(task_id, data, db)

@task_routes.delete("/delete_task/{task_id}", status_code= status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int , db = Depends(get_db)):
    return controllers.delete_task_controller(task_id,db)