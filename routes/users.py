from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from config.database import get_db
from models.users import User
from schemas.users import UserCreate, UserResponse


router = APIRouter(
    prefix="/users",
    tags=["users"],
)

# Index Route
@router.get("/")
def get_users(db: Session = Depends(get_db)):
    try:
        result = db.execute(select(User))
        users = [UserResponse.model_validate(row).model_dump() for row in result.scalars()]
        return {"users": users}
    except Exception as e:
        return {"error": str(e)}
    
# Get User by ID 
@router.get("/get/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    try:
        result = db.execute(select(User).where(User.id == user_id))
        user = result.scalar()
        if user:
            return {"user": UserResponse.model_validate(user).model_dump()}
        else:
            return {"error": "User not found"}
    except Exception as e:
        return {"error": str(e)}
    
# Create User
@router.post("/add")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        db_user = User(**user.model_dump())
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return {"user": UserResponse.model_validate(db_user).model_dump()}
    except Exception as e:
        db.rollback()
        if "UniqueViolation" in str(e):
            return {"error": "Email already exists"}
        return {"error": str(e)}