from database import get_db

db = get_db()

# Clear existing data
db.patients.drop()
db.doctors.drop()
db.appointments.drop()
db.billing.drop()
db.wards.drop()
db.pharmacy.drop()

# Patients
db.patients.insert_many([
    {"patient_id": "P001", "name": "Ravi Kumar", "age": 34, "gender": "Male", "blood_group": "B+", "contact": "9876543210", "address": "Hyderabad, Telangana", "medical_history": ["Diabetes", "Hypertension"]},
    {"patient_id": "P002", "name": "Anita Sharma", "age": 28, "gender": "Female", "blood_group": "A+", "contact": "9123456789", "address": "Secunderabad, Telangana", "medical_history": ["None"]},
    {"patient_id": "P003", "name": "Suresh Reddy", "age": 56, "gender": "Male", "blood_group": "O+", "contact": "9988776655", "address": "Warangal, Telangana", "medical_history": ["Heart Disease"]},
    {"patient_id": "P004", "name": "Meena Patel", "age": 41, "gender": "Female", "blood_group": "AB-", "contact": "9345678901", "address": "Nizamabad, Telangana", "medical_history": ["Asthma"]}
])

# Doctors
db.doctors.insert_many([
    {"doctor_id": "D001", "name": "Dr. Priya Sharma", "specialization": "Cardiology", "contact": "9111222333", "email": "priya@hospital.com", "shift": "Morning", "ward": "W001", "qualification": "MBBS, MD", "experience": 12},
    {"doctor_id": "D002", "name": "Dr. Arjun Rao", "specialization": "Orthopedics", "contact": "9222333444", "email": "arjun@hospital.com", "shift": "Evening", "ward": "W002", "qualification": "MBBS, MS", "experience": 8},
    {"doctor_id": "D003", "name": "Dr. Kavitha Iyer", "specialization": "Pediatrics", "contact": "9333444555", "email": "kavitha@hospital.com", "shift": "Morning", "ward": "W003", "qualification": "MBBS, DCH", "experience": 15}
])

# Appointments
db.appointments.insert_many([
    {"appointment_id": "A001", "patient_id": "P001", "doctor_id": "D001", "date": "2024-04-10", "time": "10:30", "status": "Completed", "type": "Consultation", "notes": "Follow-up for BP check"},
    {"appointment_id": "A002", "patient_id": "P002", "doctor_id": "D003", "date": "2024-04-12", "time": "11:00", "status": "Scheduled", "type": "Routine Checkup", "notes": "Annual checkup"},
    {"appointment_id": "A003", "patient_id": "P003", "doctor_id": "D001", "date": "2024-04-15", "time": "09:00", "status": "Scheduled", "type": "Follow-up", "notes": "Post-surgery review"},
    {"appointment_id": "A004", "patient_id": "P004", "doctor_id": "D002", "date": "2024-04-08", "time": "14:00", "status": "Cancelled", "type": "Consultation", "notes": "Knee pain evaluation"}
])

# Billing
db.billing.insert_many([
    {"bill_id": "B001", "patient_id": "P001", "appointment_id": "A001", "amount": 1500, "payment_mode": "UPI", "payment_status": "Paid", "date": "2024-04-10", "description": "Consultation + ECG"},
    {"bill_id": "B002", "patient_id": "P003", "appointment_id": "A003", "amount": 8500, "payment_mode": "Insurance", "payment_status": "Pending", "date": "2024-04-15", "description": "Post-surgery follow-up"},
    {"bill_id": "B003", "patient_id": "P002", "appointment_id": "A002", "amount": 800, "payment_mode": "Cash", "payment_status": "Paid", "date": "2024-04-12", "description": "Routine checkup"}
])

# Wards
db.wards.insert_many([
    {"ward_id": "W001", "name": "Cardiac Ward", "type": "ICU", "floor": 2, "total_beds": 10, "occupied_beds": 7, "head_doctor": "Dr. Priya Sharma"},
    {"ward_id": "W002", "name": "Ortho Ward", "type": "Surgical", "floor": 3, "total_beds": 20, "occupied_beds": 12, "head_doctor": "Dr. Arjun Rao"},
    {"ward_id": "W003", "name": "Pediatric Ward", "type": "Pediatric", "floor": 1, "total_beds": 15, "occupied_beds": 5, "head_doctor": "Dr. Kavitha Iyer"},
    {"ward_id": "W004", "name": "General Ward A", "type": "General", "floor": 1, "total_beds": 30, "occupied_beds": 22, "head_doctor": "TBD"}
])

# Pharmacy
db.pharmacy.insert_many([
    {"medicine_id": "M001", "name": "Metformin 500mg", "category": "Anti-diabetic", "stock": 500, "price_per_unit": 2.50, "supplier": "Sun Pharma", "expiry_date": "2026-06-01"},
    {"medicine_id": "M002", "name": "Amlodipine 5mg", "category": "Antihypertensive", "stock": 300, "price_per_unit": 3.20, "supplier": "Cipla", "expiry_date": "2025-12-01"},
    {"medicine_id": "M003", "name": "Amoxicillin 250mg", "category": "Antibiotic", "stock": 800, "price_per_unit": 1.80, "supplier": "Ranbaxy", "expiry_date": "2025-08-15"},
    {"medicine_id": "M004", "name": "Paracetamol 500mg", "category": "Analgesic", "stock": 1200, "price_per_unit": 0.80, "supplier": "GSK", "expiry_date": "2027-01-01"}
])

print("Sample data inserted successfully for all 6 modules!")
