-- Optional sample data for testing
INSERT INTO specialties (name) VALUES ('General Practitioner'), ('Dentist'), ('Cardiologist');

INSERT INTO doctors (full_name, phone, specialty_id)
VALUES ('Dr. Alice Kim', '0712345678', 1),
       ('Dr. Brian Ochieng', '0712345679', 2);

INSERT INTO patients (full_name, age, gender, phone)
VALUES ('John Doe', 28, 'Male', '0700000001'),
       ('Mary Njeri', 34, 'Female', '0700000002');

INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason)
VALUES (1, 1, '2025-09-25', '10:30:00', 'Routine Checkup'),
       (2, 2, '2025-09-26', '14:00:00', 'Tooth Pain');
