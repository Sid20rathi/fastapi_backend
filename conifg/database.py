from fastapi import FastAPI
from sqlmodel import create_engine, Session
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
load_dotenv()



DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL,echo=True)

dblocal = sessionmaker(autocommit=False, autoflush=False, bind=engine,class_= Session )


def get_db():
    db = dblocal()
    try:
        yield db
    finally:
        db.close()





