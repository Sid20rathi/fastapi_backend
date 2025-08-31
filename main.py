from fastapi import FastAPI , HTTPException

from routes.user_route import user_route
from routes.todo_route import todo_router
import uvicorn


app = FastAPI()




app.include_router(user_route,prefix="/user",tags=["User"])
app.include_router(todo_router, prefix="/todo", tags=["Todos"])



@app.get("/health")
def health():
    return {"message":"Application is live"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000,reload = True)