from fastapi import Request, HTTPException, Depends
from jwt.exceptions import InvalidTokenError
from sqlalchemy.orm import Session
from src.utils.settings import settings
from src.user.models import Usermodel
from src.utils.db import get_db
import jwt

def is_authenticated(request:Request, db:Session = Depends(get_db)):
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