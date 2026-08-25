from fastapi import Depends, FastAPI
from sqlalchemy import text
from config.database import get_db
from sqlalchemy.orm import Session
from routes import users

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/status")
def check_status(db: Session = Depends(get_db)):
    try:
        result = db.execute(text("SELECT 1"))
        return {"message": "Connection successful!", "result": result.scalar()}
    except Exception as e:
        return {"error": str(e)}
    
    
app.include_router(users.router)