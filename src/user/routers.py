from fastapi import APIRouter, Depends, status, Request, Response, BackgroundTasks
from src.user.dtos import UserSchema, UserResponseSchema, LoginSchema
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.user import controllers

user_routes = APIRouter(prefix='/user')

@user_routes.post("/register",response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def user_register(data:UserSchema, bg_task:BackgroundTasks, db:Session = Depends(get_db)):
    return await controllers.register(data,bg_task, db)

@user_routes.post("/login", status_code=status.HTTP_200_OK)
def login_user(data: LoginSchema,response:Response, db:Session = Depends(get_db)):
    return controllers.login_user(data, db, response)

@user_routes.get("/is_auth",status_code=status.HTTP_200_OK, response_model=UserResponseSchema)
def is_auth(request:Request, db:Session = Depends(get_db)):
    return controllers.is_authenticated(request, db)