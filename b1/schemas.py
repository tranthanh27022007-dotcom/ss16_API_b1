from pydantic import BaseModel


class StudentCreate(BaseModel):
    student_code: str
    full_name: str
    class_id: int