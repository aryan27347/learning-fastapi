from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    firstName: str = Field(min_length=1, max_length=50)
    lastName: str = Field(min_length=1, max_length=50)
    email: str
    password: str = Field(min_length=8, max_length=128)
    age: Optional[int] = Field(default=None, ge=0, le=150)


class UserUpdate(BaseModel):
    firstName: Optional[str] = Field(default=None, min_length=1, max_length=50)
    lastName: Optional[str] = Field(default=None, min_length=1, max_length=50)
    email: Optional[str] = None
    age: Optional[int] = Field(default=None, ge=0, le=150)


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    firstName: str
    lastName: str
    email: str
    age: Optional[int] = None
    isActive: bool
    createdAt: datetime


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    accessToken: str
    tokenType: str = "bearer"


class UserListResponse(BaseModel):
    total: int
    skip: int
    limit: int
    users: list[UserResponse]
