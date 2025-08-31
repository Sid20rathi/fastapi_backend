from sqlmodel import Field, SQLModel
from typing import Optional



class Login(SQLModel):
    email : str 
    password : str



class update_todo(SQLModel):
    title : Optional[str]
    description : Optional[str]