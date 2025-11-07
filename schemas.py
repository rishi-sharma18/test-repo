"""Pydantic schemas for request/response validation.

Separate schemas are defined for creating, updating, and reading a user.
The ``User`` schema is used for responses and excludes internal
database details.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional


class UserBase(BaseModel):
    name: str
    email: EmailStr
    is_active: bool = True


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None


class UserInDB(UserBase):
    id: int

    class Config:
        orm_mode = True


class UserOut(UserInDB):
    pass
