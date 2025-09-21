# models.py
from sqlalchemy import Column, Integer, String, Text, Enum, ForeignKey, Date, Time, TIMESTAMP
from sqlalchemy.orm import relationship
from database import Base
import enum

# Enum for gender and appointment status
class GenderEnum(enum.Enum):
    Male = "Male"
    Female = "Female"
    Other = "Other"

class AppointmentStatusEnum(enum.Enum):
    Scheduled = "Scheduled"
    Completed = "Completed"
    Cancelled = "Cancelled"

class Specialty(Base):
    __tablename__ = "specialties"

    specialty_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)

    doctors = relationship("Doctor", back_populates="specialty")


class Doctor(Base):
    __tablename__ = "doctors"

    doctor_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(150), nullable=False)
    phone = Column(String(20), unique=True)
    specialty_id = Column(Integer, ForeignKey("specialties.specialty_id"))

    specialty = relationship("Specialty", back_populates="doctors")
    appointments = relationship("Appointment", back_populates="doctor")


class Patient(Base):
    __tablename__ = "patients"

    patient_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(150), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(Enum(GenderEnum), nullable=False)
    phone = Column(String(20), unique=True)
    created_at = Column(TIMESTAMP)

    appointments = relationship("Appointment", back_populates="patient")


class Appointment(Base):
    __tablename__ = "appointments"

    appointment_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.patient_id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.doctor_id"), nullable=False)
    appointment_date = Column(Date, nullable=False)
    appointment_time = Column(Time, nullable=False)
    reason = Column(Text)
    status = Column(Enum(AppointmentStatusEnum), default=AppointmentStatusEnum.Scheduled)

    patient = relationship("Patient", back_populates="appointments")
    doctor = relationship("Doctor", back_populates="appointments")
