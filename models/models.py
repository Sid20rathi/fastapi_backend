from sqlmodel import Field, SQLModel
from typing import Optional

class Users(SQLModel,table=True):
    id : int = Field(primary_key=True ,index=True)
    name: str = Field(min_length=3, max_length=100,index=True)
    email : str = Field(unique=True, index=True,nullable=False)
    password: str = Field(nullable=False)

class Todos(SQLModel, table=True):
    id : int = Field(primary_key=True, index=True)
    title :str = Field(min_length=2,max_length=100,index=True)
    description: str = Field(nullable=False)
    completed:bool = Field(default=False)
    user_id : Optional[int]= Field(default=None, foreign_key="users.id")
    