from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    name: str = Field(...)
    age: int
    email: str


class StudentUpdate(BaseModel):
    name: str = Field(...)
    age: int
    email: str
