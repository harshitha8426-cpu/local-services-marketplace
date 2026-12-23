from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class UserCreate(ORMModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role: str = "customer"


class UserOut(ORMModel):
    id: int
    name: str
    email: str
    role: str


class Token(ORMModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class LoginRequest(ORMModel):
    email: EmailStr
    password: str
