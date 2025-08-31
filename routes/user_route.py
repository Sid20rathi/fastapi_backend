from fastapi import APIRouter, HTTPException, Depends
from models.models import Users
from conifg.database import engine, get_db
from sqlmodel import Session, select
from validator.validator import Login
from utils.helper import verify_password, get_password_hash

user_route = APIRouter()

@user_route.get("/health")
def health():
    return {"message":"user route is live"}

@user_route.post("/create")
def create_user(user:Users, db:Session = Depends(get_db)):
    try:
        if not user:
            raise HTTPException(status_code=400, detail="User data is required")
        new_password = get_password_hash(user.password)
        print("old password", user.password)
        print("new password", new_password)
        User = Users(name= user.name, email=user.email, password=new_password)
        db.add(User)
        db.commit()
        db.refresh(User)
        return {"message":"User created successfully", "user":User}
    except Exception as e :
        return {"message":"Failed to create user", "error":str(e)}



@user_route.get('/all_users')
def get_user(db:Session = Depends(get_db)):
    try:
        
        statement = select(Users)
        result = db.exec(statement)

        return {"message":"Users fetched successfully", "users":result.all()}







    except Exception as e:
        return {"message":"Failed to fetch users", "error":str(e)}





@user_route.post("/login")
def login_user(data:Login , db:Session=Depends(get_db)):
    try:
        statment = select(Users).where(Users.email== data.email)
        result = db.exec(statment).first()
        if not result:
            raise HTTPException(status_code=400, detail="User not found")
        if not verify_password(data.password, result.password):
            raise HTTPException(status_code=400, detail="Invalid password")
        return {"message":"User logged in successfully", "user":result.email}


    except Exception as e:
        return {"message":"Failed to login user", "error":str(e)}




