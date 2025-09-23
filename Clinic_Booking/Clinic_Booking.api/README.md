# 🏥 Clinic Booking System

A complete **Clinic Booking Management System** built with **FastAPI** and **MySQL**, designed to manage **specialties, doctors, patients, and appointments**.  

This project was created to demonstrate:
- ✅ **Relational database design** with MySQL  
- ✅ **Proper use of constraints and relationships**  
- ✅ **A CRUD API implementation** using FastAPI & SQLAlchemy  

---

## 📑 Table of Contents
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Database Design](#-database-design)
- [Installation & Setup](#-installation--setup)
- [API Endpoints](#-api-endpoints)
- [Sample Data](#-sample-data)
- [Screenshots](#-screenshots)
- [Future Improvements](#-future-improvements)

---

## ✨ Features
- **Specialties Management:** Create, read, update, and delete medical specialties.
- **Doctors Management:** Manage doctors and link them to their specialties.
- **Patients Management:** Register patients with name, age, gender, and phone number.
- **Appointments Booking:** Schedule, view, update, and cancel appointments.
- **Relational Database:** Ensures proper relationships between entities with foreign keys.
- **Validation:** Enforces constraints like unique phone numbers, age > 0, and ENUM-based gender/status.

---

## 🛠 Tech Stack
| Layer             | Technology              |
|------------------|---------------------|
| **Backend**      | FastAPI (Python)   |
| **Database**     | MySQL + SQLAlchemy |
| **ORM**          | SQLAlchemy         |
| **Environment**  | Python-dotenv      |
| **API Docs**     | Swagger UI (built-in with FastAPI) |

---

## 🗄 Database Design

The database follows a **relational schema** with four core tables:

- **specialties** → stores medical specialties  
- **doctors** → stores doctor details and links to specialties  
- **patients** → stores patient details  
- **appointments** → links patients to doctors with date, time, reason, and status  

### ER Diagram (Conceptual)

Specialties (1) ----< Doctors (M)
Doctors (1) ----< Appointments (M) >---- (1) Patients
Each doctor belongs to one specialty.  
Each appointment links a doctor and a patient.

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Thuocecilia/week-8-Database-assignment.git
cd "cloned work"
2️⃣ Setup the Database

Ensure MySQL is installed and running. Then execute the SQL script:
3️⃣ Configure Environment Variables

Create a .env file in the project root:
DB_USER=root
DB_PASS=your_mysql_password
DB_HOST=localhost
DB_NAME=clinic_booking
(⚠️ Do not commit real passwords if repo is public!)

4️⃣ Install Dependencies
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv
5️⃣ Run the Application
uvicorn main:app --reload


The API will be available at:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc
📡 API Endpoints
Patients
Method	Endpoint	Description
POST	/patients/	Create new patient
GET	/patients/	Get all patients
GET	/patients/{id}	Get a patient by ID
PUT	/patients/{id}	Update patient
DELETE	/patients/{id}	Delete patient
Appointments
Method	Endpoint	Description
POST	/appointments/	Create appointment
GET	/appointments/	Get all appointments
GET	/appointments/{id}	Get appointment by ID
PUT	/appointments/{id}	Update appointment
DELETE	/appointments/{id}	Delete appointment
Doctors & Specialties

Similar CRUD endpoints available at:

/doctors/

/specialties/🧪 Sample Data

The clinic_booking.sql file includes sample specialties, doctors, patients, and appointments to get you started quickly.

Example:
🧪 Sample Data

The clinic_booking.sql file includes sample specialties, doctors, patients, and appointments to get you started quickly.

Example:INSERT INTO patients (full_name, age, gender, phone)
VALUES ('John Doe', 28, 'Male', '0700000001');

🚀 Future Improvements

Add user authentication for doctors/admins

Add pagination for listing patients/appointments

Add frontend (React or HTML/CSS/JS)

Add email/SMS notifications for appointment reminders

👨‍💻 Author

Cecilia Thuo
B.Tech Civil Engineering | Tech Enthusiast
📧 ceciliathuo005@gmail.com
 | 📱 0117507242
🔗 GitHub

---

### Why This README Works
✅ **Clear structure** → anyone can set up your project in 5 minutes  
✅ **Technical accuracy** → covers both database + API  
✅ **Professional tone** → looks like a real-world open-source project  
✅ **Future improvements** → shows forward-thinking  

---

Would you like me to also generate **an ER diagram (image)** for you, so you can drop it in the repo and link it under the *Database Design* section? It will make your README visually appealing and professional.
