from src.tasks.dtos import Tasks, update_task_schema
from sqlalchemy.orm import Session
from src.tasks.models import Task_model
from fastapi import HTTPException
from src.user.models import Usermodel

def create_task(task:Tasks, db:Session, user: Usermodel) :
    data = task.model_dump()
    new_task = Task_model(title = data["title"],
                          description = data["description"],
                          is_completed = data["is_completed"],
                          user_id = user.id
                          )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

def get_all_tasks(db:Session, user:Usermodel):
    tasks = db.query(Task_model).filter(Task_model.user_id == user.id)

    return tasks

def get_specific_task(task_id:int, db:Session):
    one_task = db.query(Task_model).get(task_id)

    if not one_task:
        raise HTTPException(404, detail="This particular id not exist")

    return one_task

def update_task(task_id:int, data:update_task_schema, db:Session, user: Usermodel):
    one_task = db.query(Task_model).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task not found")

    if not one_task.user_id == user.id :
        raise HTTPException(401, detail="Unauthorized for this tasks")
    
    new_task = data.model_dump(exclude_unset=True)

    for key,value in new_task.items():
        setattr(one_task,key,value)

    db.commit()
    db.refresh(one_task)
    
    return one_task

def delete_task_controller(task_id: int, db: Session, user: Usermodel):
    one_task = db.query(Task_model).get(task_id)
    if not one_task:
        raise HTTPException(404, "Task is not found")

    if not one_task.user_id == user.id :
            raise HTTPException(401, detail="Unauthorized for this tasks")

    db.delete(one_task)
    db.commit()

    return None