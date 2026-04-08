#in schemas.py we do the data validation the CRUD data type correction check
from pydantic import BaseModel
#pydantic used for data validation in fast api
class StudentCreate(BaseModel):
    name: str
    age: int
    course: str

class StudentResponse(StudentCreate):
    id:int

class Config:
    orm_mode = True


