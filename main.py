from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
import random
import string

app = FastAPI()

class StudentRegister(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    age: int = Field(ge=15, le=60)
    phone: str = Field(pattern=r"^\d{10,11}$")
    note: Optional[str] = Field(default=None, max_length=200)

@app.post("/students/register")
def register_student(student: StudentRegister):
    student_id = "HV-" + "".join(random.choices(string.digits, k=5))
    
    standardized_name = student.full_name.title()
    standardized_email = student.email.lower()
    
    return {
        "message": "Đăng ký học viên thành công",
        "data": {
            "student_code": student_id,
            "full_name": standardized_name,
            "email": standardized_email,
            "age": student.age,
            "phone": student.phone,
            "note": student.note
        }
    }