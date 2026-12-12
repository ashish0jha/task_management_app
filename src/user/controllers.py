from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.user.dtos import UserSchema
from src.user.models import Usermodel
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()
def get_hashed_password(password:str):
    return password_hash.hash(password)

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