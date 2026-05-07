from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="Hospital"
)
cursor = db.cursor()
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/patients')
def patient():
    cursor.execute("SELECT * FROM Patient")
    patients = cursor.fetchall()
    return render_template('Patient.html', patients=patients)

@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    contact = request.form['contact']

    cursor.execute(
        "INSERT INTO Patient (name, age, gender, contact) VALUES (%s, %s, %s, %s)",
        (name, age, gender, contact)
    )
    db.commit()

    return redirect('/patients')

@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM Patient WHERE patient_id = %s", (id,))
    db.commit()
    return redirect('/patients')

@app.route('/doctors')
def doctors():
    cursor.execute("SELECT * FROM Doctor")
    data = cursor.fetchall()
    return render_template('Doctor.html', doctors=data)

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    name = "Dr. " + request.form['name']
    specialization = request.form['specialization']
    contact = request.form['contact']

    cursor.execute(
        "INSERT INTO Doctor (name, specialization, contact) VALUES (%s, %s, %s)",
        (name, specialization, contact)
    )
    db.commit()

    return redirect('/doctors')

@app.route('/delete_doctor/<int:id>')
def delete_doctor(id):
    cursor.execute("DELETE FROM Doctor WHERE doctor_id = %s", (id,))
    db.commit()

    return redirect('/doctors')

@app.route('/appointments')
def appointments():
    # get patients
    cursor.execute("SELECT * FROM Patient")
    patients = cursor.fetchall()

    # get doctors
    cursor.execute("SELECT * FROM Doctor")
    doctors = cursor.fetchall()

    # get appointment data (JOIN)
    cursor.execute("""
        SELECT a.appointment_id, p.name, d.name, a.appointment_date, a.appointment_time
        FROM Appointment a
        JOIN Patient p ON a.patient_id = p.patient_id
        JOIN Doctor d ON a.doctor_id = d.doctor_id
    """)
    data = cursor.fetchall()

    return render_template(
        'Appointment.html',
        patients=patients,
        doctors=doctors,
        appointments=data
    )

@app.route('/add_appointment', methods=['POST'])
def add_appointment():
    patient_id = request.form['patient_id']
    doctor_id = request.form['doctor_id']
    date = request.form['date']
    time = request.form['time']

    cursor.execute(
        "INSERT INTO Appointment (patient_id, doctor_id, appointment_date, appointment_time) VALUES (%s, %s, %s, %s)",
        (patient_id, doctor_id, date, time)
    )
    db.commit()

    return redirect('/appointments')
@app.route('/delete_appointment/<int:id>')
def delete_appointment(id):
    cursor.execute(
        "DELETE FROM Appointment WHERE appointment_id = %s",
        (id,)
    )
    db.commit()

    return redirect('/appointments')

@app.route('/billing')
def billing():
    cursor.execute("SELECT * FROM Patient")
    patients = cursor.fetchall()

    cursor.execute("""
        SELECT b.bill_id, p.name, b.amount, b.bill_date
        FROM Billing b
        JOIN Patient p ON b.patient_id = p.patient_id
    """)
    bills = cursor.fetchall()

    return render_template('Billing.html', patients=patients, bills=bills)


@app.route('/add_bill', methods=['POST'])
def add_bill():
    patient_id = request.form['patient_id']
    amount = request.form['amount']
    date = request.form['date']

    cursor.execute(
        "INSERT INTO Billing (patient_id, amount, bill_date) VALUES (%s, %s, %s)",
        (patient_id, amount, date)
    )
    db.commit()

    return redirect('/billing')


@app.route('/delete_bill/<int:id>')
def delete_bill(id):
    cursor.execute("DELETE FROM Billing WHERE bill_id = %s", (id,))
    db.commit()

    return redirect('/billing')

app.run(debug=True)