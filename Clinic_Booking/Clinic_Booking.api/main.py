from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import engine, Base, get_db

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Clinic Booking System")

# --- Patients CRUD ---
@app.post("/patients/", response_model=schemas.PatientOut)
def create_patient(patient: schemas.PatientCreate, db: Session = Depends(get_db)):
    db_patient = models.Patient(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

@app.get("/patients/", response_model=list[schemas.PatientOut])
def read_patients(db: Session = Depends(get_db)):
    return db.query(models.Patient).all()

@app.get("/patients/{patient_id}", response_model=schemas.PatientOut)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(models.Patient).filter(models.Patient.patient_id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient

@app.put("/patients/{patient_id}", response_model=schemas.PatientOut)
def update_patient(patient_id: int, patient_data: schemas.PatientUpdate, db: Session = Depends(get_db)):
    patient = db.query(models.Patient).filter(models.Patient.patient_id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    for key, value in patient_data.dict().items():
        setattr(patient, key, value)
    db.commit()
    db.refresh(patient)
    return patient

@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(models.Patient).filter(models.Patient.patient_id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    db.delete(patient)
    db.commit()
    return {"detail": "Patient deleted successfully"}


# --- Appointments CRUD ---
@app.post("/appointments/", response_model=schemas.AppointmentOut)
def create_appointment(appointment: schemas.AppointmentCreate, db: Session = Depends(get_db)):
    db_appointment = models.Appointment(**appointment.dict())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

@app.get("/appointments/", response_model=list[schemas.AppointmentOut])
def read_appointments(db: Session = Depends(get_db)):
    return db.query(models.Appointment).all()

@app.get("/appointments/{appointment_id}", response_model=schemas.AppointmentOut)
def get_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment = db.query(models.Appointment).filter(models.Appointment.appointment_id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appointment

@app.put("/appointments/{appointment_id}", response_model=schemas.AppointmentOut)
def update_appointment(appointment_id: int, appointment_data: schemas.AppointmentUpdate, db: Session = Depends(get_db)):
    appointment = db.query(models.Appointment).filter(models.Appointment.appointment_id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    for key, value in appointment_data.dict().items():
        setattr(appointment, key, value)
    db.commit()
    db.refresh(appointment)
    return appointment

@app.delete("/appointments/{appointment_id}")
def delete_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment = db.query(models.Appointment).filter(models.Appointment.appointment_id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    db.delete(appointment)
    db.commit()
    return {"detail": "Appointment deleted successfully"}
# --- Specialties CRUD ---
@app.post("/specialties/", response_model=dict)
def create_specialty(name: str, db: Session = Depends(get_db)):
    existing = db.query(models.Specialty).filter(models.Specialty.name == name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Specialty already exists")
    specialty = models.Specialty(name=name)
    db.add(specialty)
    db.commit()
    db.refresh(specialty)
    return {"specialty_id": specialty.specialty_id, "name": specialty.name}

@app.get("/specialties/", response_model=list[dict])
def read_specialties(db: Session = Depends(get_db)):
    specialties = db.query(models.Specialty).all()
    return [{"specialty_id": s.specialty_id, "name": s.name} for s in specialties]

@app.put("/specialties/{specialty_id}", response_model=dict)
def update_specialty(specialty_id: int, name: str, db: Session = Depends(get_db)):
    specialty = db.query(models.Specialty).filter(models.Specialty.specialty_id == specialty_id).first()
    if not specialty:
        raise HTTPException(status_code=404, detail="Specialty not found")
    specialty.name = name
    db.commit()
    db.refresh(specialty)
    return {"specialty_id": specialty.specialty_id, "name": specialty.name}

@app.delete("/specialties/{specialty_id}")
def delete_specialty(specialty_id: int, db: Session = Depends(get_db)):
    specialty = db.query(models.Specialty).filter(models.Specialty.specialty_id == specialty_id).first()
    if not specialty:
        raise HTTPException(status_code=404, detail="Specialty not found")
    db.delete(specialty)
    db.commit()
    return {"detail": "Specialty deleted successfully"}


# --- Doctors CRUD ---
@app.post("/doctors/", response_model=dict)
def create_doctor(full_name: str, phone: str, specialty_id: int, db: Session = Depends(get_db)):
    existing = db.query(models.Doctor).filter(models.Doctor.phone == phone).first()
    if existing:
        raise HTTPException(status_code=400, detail="Doctor with this phone already exists")
    doctor = models.Doctor(full_name=full_name, phone=phone, specialty_id=specialty_id)
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return {"doctor_id": doctor.doctor_id, "full_name": doctor.full_name, "phone": doctor.phone, "specialty_id": doctor.specialty_id}

@app.get("/doctors/", response_model=list[dict])
def read_doctors(db: Session = Depends(get_db)):
    doctors = db.query(models.Doctor).all()
    return [
        {
            "doctor_id": d.doctor_id,
            "full_name": d.full_name,
            "phone": d.phone,
            "specialty_id": d.specialty_id
        } for d in doctors
    ]

@app.put("/doctors/{doctor_id}", response_model=dict)
def update_doctor(doctor_id: int, full_name: str, phone: str, specialty_id: int, db: Session = Depends(get_db)):
    doctor = db.query(models.Doctor).filter(models.Doctor.doctor_id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    doctor.full_name = full_name
    doctor.phone = phone
    doctor.specialty_id = specialty_id
    db.commit()
    db.refresh(doctor)
    return {"doctor_id": doctor.doctor_id, "full_name": doctor.full_name, "phone": doctor.phone, "specialty_id": doctor.specialty_id}

@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(models.Doctor).filter(models.Doctor.doctor_id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    db.delete(doctor)
    db.commit()
    return {"detail": "Doctor deleted successfully"}
