from ml_model import predict_health
from ai_service import generate_remark
from flask import Flask, render_template, request, redirect
from model import db, Patient
from datetime import datetime, date
import re

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    patients = Patient.query.all()
    return render_template('index.html', patients=patients)


@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':

        full_name = request.form['full_name']
        dob = request.form['dob']
        email = request.form['email']
        glucose = request.form['glucose']
        haemoglobin = request.form['haemoglobin']
        cholesterol = request.form['cholesterol']

        error = None

        # Email validation
        if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
            error = "Invalid email address. Must be in format: user@domain.com"

        # DOB validation
        elif not dob:
            error = "Date of birth is required."
        else:
            try:
                dob_date = datetime.strptime(dob, '%Y-%m-%d').date()
                if dob_date >= date.today():
                    error = "Date of birth cannot be today or a future date."
            except ValueError:
                error = "Invalid date of birth — this date does not exist in the calendar."

        # Numeric validation
        if not error:
            try:
                glucose = float(glucose)
                haemoglobin = float(haemoglobin)
                cholesterol = float(cholesterol)
            except ValueError:
                error = "Glucose, Haemoglobin and Cholesterol must be numeric values."

        if error:
            return render_template('add_patient.html', error=error)

        # ML Prediction
        prediction = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        # AI Remark
        remark = generate_remark(
            prediction,
            glucose,
            haemoglobin,
            cholesterol
        )

        # Save to Database
        patient = Patient(
            full_name=full_name,
            dob=dob,
            email=email,
            glucose=glucose,
            haemoglobin=haemoglobin,
            cholesterol=cholesterol,
            prediction=prediction,
            remarks=remark
        )

        db.session.add(patient)
        db.session.commit()

        return redirect('/')

    return render_template('add_patient.html')


@app.route('/delete/<int:id>')
def delete_patient(id):
    patient = Patient.query.get(id)
    db.session.delete(patient)
    db.session.commit()
    return redirect('/')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):
    patient = Patient.query.get(id)

    if request.method == 'POST':

        email = request.form['email']
        dob = request.form['dob']
        error = None

        # Email validation
        if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
            error = "Invalid email address. Must be in format: user@domain.com"

        # DOB validation
        else:
            try:
                dob_date = datetime.strptime(dob, '%Y-%m-%d').date()
                if dob_date >= date.today():
                    error = "Date of birth cannot be today or a future date."
            except ValueError:
                error = "Invalid date of birth — this date does not exist in the calendar."

        if error:
            return render_template(
                'edit_patient.html',
                patient=patient,
                error=error
            )

        patient.full_name = request.form['full_name']
        patient.dob = dob
        patient.email = email
        patient.glucose = float(request.form['glucose'])
        patient.haemoglobin = float(request.form['haemoglobin'])
        patient.cholesterol = float(request.form['cholesterol'])

        # ML Prediction
        patient.prediction = predict_health(
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol
        )

        # AI Remark
        patient.remarks = generate_remark(
            patient.prediction,
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol
        )

        db.session.commit()

        return redirect('/')

    return render_template('edit_patient.html', patient=patient)


if __name__ == '__main__':
    app.run(debug=True)