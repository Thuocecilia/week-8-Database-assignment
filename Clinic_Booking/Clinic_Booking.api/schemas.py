# schemas.py
from pydantic import BaseModel
from typing import Optional
import datetime
from enum import Enum

# --- Enums for API input ---
class GenderEnum(str, Enum):
    Male = "Male"
    Female = "Female"
    Other = "Other"

class AppointmentStatusEnum(str, Enum):
    Scheduled = "Scheduled"
    Completed = "Completed"
    Cancelled = "Cancelled"

# --- Patient Schemas ---
class PatientBase(BaseModel):
    full_name: str
    age: int
    gender: GenderEnum
    phone: Optional[str]

class PatientCreate(PatientBase):
    pass

class PatientUpdate(PatientBase):
    pass

class PatientOut(PatientBase):
    patient_id: int
    created_at: datetime.datetime

    class Config:
        orm_mode = True


# --- Appointment Schemas ---
class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: datetime.date
    appointment_time: datetime.time
    reason: Optional[str]
    status: Optional[AppointmentStatusEnum] = AppointmentStatusEnum.Scheduled

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(AppointmentBase):
    pass

class AppointmentOut(AppointmentBase):
    appointment_id: int

    class Config:
        orm_mode = True
