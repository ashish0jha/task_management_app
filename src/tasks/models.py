from sqlalchemy import Column, Integer, String, Boolean
from src.utils.db import Base

class Task_model(Base):
    __tablename__ = 'user_tasks'

    id = Column(Integer, autoincrement=True, primary_key=True)
    title = Column(String)
    description = Column(String)
    is_completed = Column(Boolean,default=False)