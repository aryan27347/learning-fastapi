from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from config.database import get_db
from core.dependencies import get_current_user
from models.users import User
from schemas.users import UserListResponse, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=UserListResponse)
def get_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    search: str | None = Query(default=None, max_length=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    statement = select(User)

    if search:
        search_pattern = f"%{search.strip()}%"
        statement = statement.where(
            or_(
                User.firstName.ilike(search_pattern),
                User.lastName.ilike(search_pattern),
                User.email.ilike(search_pattern),
            )
        )

    count_statement = select(func.count()).select_from(User)
    if search:
        search_pattern = f"%{search.strip()}%"
        count_statement = count_statement.where(
            or_(
                User.firstName.ilike(search_pattern),
                User.lastName.ilike(search_pattern),
                User.email.ilike(search_pattern),
            )
        )

    total = db.execute(count_statement).scalar_one()
    users = db.execute(statement.offset(skip).limit(limit)).scalars().all()
    return {"total": total, "skip": skip, "limit": limit, "users": users}


@router.get("/me", response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    user = db.execute(select(User).where(User.id == user_id)).scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.put("/me", response_model=UserResponse)
def update_my_profile(
    update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    changes = update.model_dump(exclude_unset=True)

    if "email" in changes:
        changes["email"] = changes["email"].strip().lower()

    for field, value in changes.items():
        setattr(current_user, field, value)

    try:
        db.commit()
        db.refresh(current_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered")

    return current_user


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
def delete_my_account(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db.delete(current_user)
    db.commit()
    return None