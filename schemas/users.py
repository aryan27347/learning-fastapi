from typing import Optional

from pydantic import BaseModel


class UserCreate(BaseModel):
    firstName: str
    lastName: str
    email: str
    age: Optional[int] = None
    
class UserResponse(BaseModel):
    id: int
    firstName: str
    lastName: str
    email: str
    age: Optional[int] = None
    
    class Config:
        from_attributes = True