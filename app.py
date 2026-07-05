from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from database import get_db
from bson import ObjectId

app = Flask(__name__)
CORS(app)

def fix_id(doc):
    doc["_id"] = str(doc["_id"])
    return doc

@app.route('/')
def index():
    return render_template('index.html')

# =====================
# PATIENTS
# =====================

@app.route("/patients", methods=["GET"])
def get_patients():
    db = get_db()
    patients = list(db.patients.find())
    return jsonify([fix_id(p) for p in patients])

@app.route("/patients", methods=["POST"])
def add_patient():
    db = get_db()
    data = request.json
    result = db.patients.insert_one(data)
    return jsonify({"message": "Patient added", "id": str(result.inserted_id)}), 201

@app.route("/patients/<id>", methods=["GET"])
def get_patient(id):
    db = get_db()
    patient = db.patients.find_one({"_id": ObjectId(id)})
    if patient:
        return jsonify(fix_id(patient))
    return jsonify({"message": "Patient not found"}), 404

@app.route("/patients/<id>", methods=["PUT"])
def update_patient(id):
    db = get_db()
    data = request.json
    db.patients.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Patient updated"})

@app.route("/patients/<id>", methods=["DELETE"])
def delete_patient(id):
    db = get_db()
    db.patients.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Patient deleted"})

# =====================
# DOCTORS
# =====================

@app.route("/doctors", methods=["GET"])
def get_doctors():
    db = get_db()
    doctors = list(db.doctors.find())
    return jsonify([fix_id(d) for d in doctors])

@app.route("/doctors", methods=["POST"])
def add_doctor():
    db = get_db()
    data = request.json
    result = db.doctors.insert_one(data)
    return jsonify({"message": "Doctor added", "id": str(result.inserted_id)}), 201

@app.route("/doctors/<id>", methods=["GET"])
def get_doctor(id):
    db = get_db()
    doctor = db.doctors.find_one({"_id": ObjectId(id)})
    if doctor:
        return jsonify(fix_id(doctor))
    return jsonify({"message": "Doctor not found"}), 404

@app.route("/doctors/<id>", methods=["PUT"])
def update_doctor(id):
    db = get_db()
    data = request.json
    db.doctors.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Doctor updated"})

@app.route("/doctors/<id>", methods=["DELETE"])
def delete_doctor(id):
    db = get_db()
    db.doctors.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Doctor deleted"})

# =====================
# APPOINTMENTS
# =====================

@app.route("/appointments", methods=["GET"])
def get_appointments():
    db = get_db()
    appointments = list(db.appointments.find())
    return jsonify([fix_id(a) for a in appointments])

@app.route("/appointments", methods=["POST"])
def add_appointment():
    db = get_db()
    data = request.json
    result = db.appointments.insert_one(data)
    return jsonify({"message": "Appointment booked", "id": str(result.inserted_id)}), 201

@app.route("/appointments/<id>", methods=["GET"])
def get_appointment(id):
    db = get_db()
    appointment = db.appointments.find_one({"_id": ObjectId(id)})
    if appointment:
        return jsonify(fix_id(appointment))
    return jsonify({"message": "Appointment not found"}), 404

@app.route("/appointments/<id>", methods=["PUT"])
def update_appointment(id):
    db = get_db()
    data = request.json
    db.appointments.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Appointment updated"})

@app.route("/appointments/<id>", methods=["DELETE"])
def delete_appointment(id):
    db = get_db()
    db.appointments.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Appointment deleted"})

# =====================
# BILLING
# =====================

@app.route("/billing", methods=["GET"])
def get_bills():
    db = get_db()
    bills = list(db.billing.find())
    return jsonify([fix_id(b) for b in bills])

@app.route("/billing", methods=["POST"])
def add_bill():
    db = get_db()
    data = request.json
    result = db.billing.insert_one(data)
    return jsonify({"message": "Bill created", "id": str(result.inserted_id)}), 201

@app.route("/billing/<id>", methods=["GET"])
def get_bill(id):
    db = get_db()
    bill = db.billing.find_one({"_id": ObjectId(id)})
    if bill:
        return jsonify(fix_id(bill))
    return jsonify({"message": "Bill not found"}), 404

@app.route("/billing/<id>", methods=["PUT"])
def update_bill(id):
    db = get_db()
    data = request.json
    db.billing.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Bill updated"})

@app.route("/billing/<id>", methods=["DELETE"])
def delete_bill(id):
    db = get_db()
    db.billing.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Bill deleted"})

# =====================
# WARDS
# =====================

@app.route("/wards", methods=["GET"])
def get_wards():
    db = get_db()
    wards = list(db.wards.find())
    return jsonify([fix_id(w) for w in wards])

@app.route("/wards", methods=["POST"])
def add_ward():
    db = get_db()
    data = request.json
    result = db.wards.insert_one(data)
    return jsonify({"message": "Ward added", "id": str(result.inserted_id)}), 201

@app.route("/wards/<id>", methods=["GET"])
def get_ward(id):
    db = get_db()
    ward = db.wards.find_one({"_id": ObjectId(id)})
    if ward:
        return jsonify(fix_id(ward))
    return jsonify({"message": "Ward not found"}), 404

@app.route("/wards/<id>", methods=["PUT"])
def update_ward(id):
    db = get_db()
    data = request.json
    db.wards.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Ward updated"})

@app.route("/wards/<id>", methods=["DELETE"])
def delete_ward(id):
    db = get_db()
    db.wards.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Ward deleted"})

# =====================
# PHARMACY
# =====================

@app.route("/pharmacy", methods=["GET"])
def get_medicines():
    db = get_db()
    medicines = list(db.pharmacy.find())
    return jsonify([fix_id(m) for m in medicines])

@app.route("/pharmacy", methods=["POST"])
def add_medicine():
    db = get_db()
    data = request.json
    result = db.pharmacy.insert_one(data)
    return jsonify({"message": "Medicine added", "id": str(result.inserted_id)}), 201

@app.route("/pharmacy/<id>", methods=["GET"])
def get_medicine(id):
    db = get_db()
    medicine = db.pharmacy.find_one({"_id": ObjectId(id)})
    if medicine:
        return jsonify(fix_id(medicine))
    return jsonify({"message": "Medicine not found"}), 404

@app.route("/pharmacy/<id>", methods=["PUT"])
def update_medicine(id):
    db = get_db()
    data = request.json
    db.pharmacy.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Medicine updated"})

@app.route("/pharmacy/<id>", methods=["DELETE"])
def delete_medicine(id):
    db = get_db()
    db.pharmacy.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Medicine deleted"})

# =====================
# RUN SERVER
# =====================

if __name__ == "__main__":
    app.run(debug=True, port=5000)




