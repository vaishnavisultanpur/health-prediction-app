from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100))
    dob = db.Column(db.String(20))
    email = db.Column(db.String(100))
    glucose = db.Column(db.Float)
    haemoglobin = db.Column(db.Float)
    cholesterol = db.Column(db.Float)
    prediction = db.Column(db.String(50))
    remarks = db.Column(db.Text)   # ← single column, stores Gemini response