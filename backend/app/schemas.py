from pydantic import BaseModel
from typing import Optional
import datetime

class UserCreate(BaseModel):
    username: str
    password: str
    role: Optional[str] = 'patient'

class UserOut(BaseModel):
    id: int
    username: str
    role: str
    class Config:
        orm_mode = True

class RecordCreate(BaseModel):
    title: str
    content: Optional[str] = None

class RecordOut(BaseModel):
    id: int
    owner_id: int
    title: str
    content: Optional[str]
    filename: Optional[str]
    created_at: datetime.datetime
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str
