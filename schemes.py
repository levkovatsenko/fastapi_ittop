from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    firstname: str = Field(min_length=2, max_length=50)
    lastname: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=0, lt=150)
    phone: str | None = Field(min_length=2, max_length=20)

class Student(StudentCreate):
    id: int

    class Config:
        orm_mode = True