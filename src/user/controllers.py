from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.user.dtos import UserSchema, LoginSchema
from src.user.models import Usermodel
from pwdlib import PasswordHash
from src.utils.settings import settings
from datetime import datetime, timedelta
import jwt

password_hash = PasswordHash.recommended()

def get_hashed_password(password:str):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def register(data:UserSchema,db: Session):
    is_username = db.query(Usermodel).filter(Usermodel.username == data.username).first()

    if is_username:
        raise HTTPException(400, detail='username already exists...')

    is_email = db.query(Usermodel).filter(Usermodel.email == data.email).first()

    if is_email:
        raise HTTPException(400, detail='email already exists...')

    hashed_password = get_hashed_password(data.password)

    new_user = Usermodel(
        name = data.name,
        username = data.username,
        hash_password = hashed_password,
        email = data.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def login_user(data:LoginSchema, db: Session):
    user = db.query(Usermodel).filter(Usermodel.username == data.username).first()
    if not user:
        raise HTTPException(404, detail="User does not exist")

    if not verify_password(data.password, user.hash_password):
        raise HTTPException(400, detail="Wrong password")

    exp_time = datetime.now() + timedelta(minutes=settings.EXPIRY_TIME)

    token = jwt.encode({"_id":user.id, "exp":exp_time}, settings.SECRET_KEY, settings.ALGORITHM)

    return {"token":token}


     