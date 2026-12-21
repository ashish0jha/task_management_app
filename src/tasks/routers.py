from fastapi import APIRouter, Depends, status
from src.tasks import controllers
from src.tasks.dtos import Tasks, update_task_schema, task_response_schema
from src.utils.db import get_db
from typing import List
from sqlalchemy.orm import Session
from src.utils.helpers import is_authenticated
from src.user.models import Usermodel

task_routes = APIRouter(prefix="/tasks")

@task_routes.post("/create_task", response_model= task_response_schema , status_code= status.HTTP_201_CREATED)
def create_user_task(tasks:Tasks, db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)):
    return controllers.create_task(tasks,db,user)

@task_routes.get("/get_all_tasks", response_model=List[task_response_schema], status_code= status.HTTP_200_OK)
def get_all_tasks_from_db(db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)):
    return controllers.get_all_tasks(db,user)

@task_routes.get("/get_by_id/{task_id}", response_model=task_response_schema, status_code=status.HTTP_200_OK)
def get_task_by_id(task_id:int,db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)):
    return controllers.get_specific_task(task_id, db)

@task_routes.put("/update_task/{task_id}",response_model=task_response_schema, status_code=status.HTTP_201_CREATED)
def update_task(task_id:int, data:update_task_schema, db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)):
    return controllers.update_task(task_id, data, db, user)

@task_routes.delete("/delete_task/{task_id}", response_model=None, status_code= status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int , db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)):
    return controllers.delete_task_controller(task_id, db, user)