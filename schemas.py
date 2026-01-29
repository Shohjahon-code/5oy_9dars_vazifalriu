from pydantic import BaseModel


class DoctorCreate(BaseModel):
    full_name: str
    specialization: str

class DoctorResponse(DoctorCreate):
    id: int

    class Config:
        from_attributes = True




class PatientCreate(BaseModel):
    full_name: str
    age: int
    doctor_id: int

class PatientResponse(PatientCreate):
    id: int

    class Config:
        from_attributes = True
