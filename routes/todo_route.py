from fastapi import APIRouter, HTTPException, Depends
from models.models import Users, Todos
from conifg.database import engine, get_db
from sqlmodel import Session, select
from validator.validator import update_todo

todo_router = APIRouter()

@todo_router.get('/health')
def check_health():
    return {'message': 'Todos API is live'}



@todo_router.post('/create')
def create_todo(todo:Todos, db :Session = Depends(get_db)):
    try:
        if not todo:
            raise HTTPException(status_code=400, detail="Todo data is required")
        db.add(todo)
        db.commit()
        db.refresh(todo)
        return {"message":"Todo created successfully", "todo":todo}
    



    except Exception as e:
        return {"message":"Failed to create todo", "error":str(e)}





@todo_router.get('/all_todos')
def get_all__todos(db:Session = Depends(get_db)):
    try:
        statement = select(Todos)
        result = db.exec(statement)

        return {"message":"Todos fetched successfully", "todos":result.all()}
    except Exception as e:
        return {"message":"Failed to fetch todos", "error":str(e)}


@todo_router.get('/{todo_id}')
def get_todo(todo_id:int,db:Session = Depends(get_db)):
    try:
        statement  = select(Todos).where(Todos.id == todo_id)
        result = db.exec(statement).first()
        if not result:
            raise HTTPException(status_code=404, detail="Todo not found")
        return {"message":"Todo fetched successfully", "todo":result}

    except Exception as e:
        return {"message":"Failed to fetch todo", "error":str(e)}
  

@todo_router.put('/update/{todo_id}')
def update_todo(todo_id:int, update_data : update_todo, db:Session = Depends(get_db)):
    try:
        statement = select(Todos).where(Todos.id == todo_id)
        result = db.exec(statement).first()
        if not result:
            raise HTTPException(status_code=404, detail="Todo not found")
        if update_data.title:
            result.title = update_data.title
        if update_data.description:
            result.description = update_data.description
        db.add(result)
        db.commit()
        db.refresh(result)
        return {"message":"Todo updated successfully", "todo":result}

    


    except Exception as e:
        return {"message":"Failed to update todo", "error":str(e)}


@todo_router.delete('/delete/{todo_id}')
def delete_todo(todo_id:int, db:Session = Depends(get_db)):
    try:
        statement = select(Todos).where(Todos.id == todo_id)
        result = db.exec(statement).first()
        if not result:
            raise HTTPException(status_code=404, detail="Todo not found")
        db.delete(result)
        db.commit()
        return {"message":"Todo deleted successfully"}
        

    


    except Exception as e:
        return {"message":"Failed to delete todo", "error":str(e)}