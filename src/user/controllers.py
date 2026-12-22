from fastapi import HTTPException, Request, Response, Cookie, BackgroundTasks
from sqlalchemy.orm import Session
from src.user.dtos import UserSchema, LoginSchema
from src.user.models import Usermodel
from pwdlib import PasswordHash
from src.utils.settings import settings
from datetime import datetime, timedelta
import jwt
from jwt import InvalidTokenError
from src.utils.mail import send_email

password_hash = PasswordHash.recommended()

def get_hashed_password(password:str):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

async def register(data:UserSchema, bg_task:BackgroundTasks,db: Session):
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

    #sending registration mail
    bg_task.add_task(send_email, [new_user.email])

    return new_user

def login_user(data:LoginSchema, db: Session, response:Response):
    user = db.query(Usermodel).filter(Usermodel.username == data.username).first()
    if not user:
        raise HTTPException(404, detail="User does not exist")

    if not verify_password(data.password, user.hash_password):
        raise HTTPException(400, detail="Wrong password")

    exp_time = datetime.now() + timedelta(minutes=settings.EXPIRY_TIME)

    token = jwt.encode({"_id":user.id, "exp":exp_time.timestamp()}, settings.SECRET_KEY, settings.ALGORITHM)

    token = "jwt " + token

    response.set_cookie(key="token",value=token,httponly=True, secure=False, samesite="lax", max_age=1800)

    return {"token":token}

def is_authenticated(request:Request, db:Session):
    try: 
        token = request.cookies.get("token")

        if not token:
            raise HTTPException(401, detail="User is not logged in")
        
        token = token.split(" ")[-1]

        data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)

        if not data:
            raise HTTPException(401, detail="Invalid Token")

        user = db.query(Usermodel).filter(Usermodel.id == data.get("_id")).first()
        if not user:
            raise HTTPException(401, detail="User Not found")

        return user

    except InvalidTokenError:
        raise HTTPException(401, detail="User is not logged in")