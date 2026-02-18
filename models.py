from database import Base
from sqlalchemy import Column, Integer, String, Boolean


class Users(Base):
    __tablename__ = 'users'

    id        = Column(Integer, primary_key=True, index=True)
    name      = Column(String(100), nullable=False)
    password  = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    phone     = Column(String(20), nullable=True)


class Todos(Base):
    __tablename__ = "todos"

    id          = Column(Integer, primary_key=True, index=True)
    title       = Column(String(200), nullable=False)
    description = Column(String(500))
    priority    = Column(Integer)
    completed   = Column(Boolean, default=False)
    name        = Column(String(100), nullable=True)