from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import text
from sqlalchemy.orm import Session

from config.database import engine, get_db
from models.users import Base
from routes import auth, users

app = FastAPI(
    title="FastAPI User API",
    description="A beginner-friendly user management API with JWT authentication.",
    version="1.0.0",
)

Base.metadata.create_all(bind=engine)


@app.get("/", tags=["health"])
def read_root():
    return {
        "name": "FastAPI User API",
        "message": "Welcome to the API!",
        "documentation": "/docs",
    }


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}


@app.get("/status", tags=["health"])
def check_status(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok", "message": "Database connection successful"}
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection failed",
        )


app.include_router(auth.router)
app.include_router(users.router)