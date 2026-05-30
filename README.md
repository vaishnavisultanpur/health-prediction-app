# Health Prediction Application

<<<<<<< HEAD
## Project Overview

This project is a Health Prediction Application developed as part of a Junior AI/ML Developer technical assessment.

The application allows users to manage patient records and predict potential health risks using a Machine Learning model built with Scikit-learn. Users can create, view, update, and delete patient records while receiving AI-generated health remarks based on blood test results.

---

## Features

### CRUD Operations

* Create new patient records
* View patient records
* Update existing patient information
* Delete patient records

### Patient Information

The application collects:

* Full Name
* Date of Birth
* Email Address
* Glucose Level
* Haemoglobin Level
* Cholesterol Level
* AI-Generated Health Remarks

### Data Validation

* Valid email format validation
* Date of birth cannot be a future date
* Blood test values must be numeric
* Required field validation

### Machine Learning Prediction

The application uses a Scikit-learn machine learning model to analyze patient blood test values and predict potential health risks.

### Persistent Storage

Patient records are stored in a database to ensure data persistence.

---

## Technology Stack

### Backend

* Python
* Flask

### Frontend

* HTML
* CSS
* Bootstrap

### Database

* SQLite

### Machine Learning

* Scikit-learn

### Version Control

* Git
* GitHub

---

## Project Structure

health-prediction-app/

├── app.py

├── model.py

├── train_model.py

├── requirements.txt

├── README.md

├── models/

├── static/

├── templates/

├── instance/

└── .gitignore

---

## Machine Learning Workflow

1. Patient enters blood test values.
2. Application validates user input.
3. The trained Scikit-learn model receives:

   * Glucose
   * Haemoglobin
   * Cholesterol
4. Model predicts potential health risk.
5. Prediction result is displayed in the Remarks field.
6. Patient data is stored in the database.

---

## Installation

### Clone Repository

git clone https://github.com/vaishnavisultanpur/health-prediction-app.git

cd health-prediction-app

### Create Virtual Environment

python -m venv venv

### Activate Environment

Windows:

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Run Application

python app.py

Open your browser and visit:

http://127.0.0.1:5000

---

## Future Improvements

* Integration with external healthcare APIs
* Enhanced machine learning models
* User authentication and authorization
* Advanced analytics dashboard
* Cloud deployment support

---

## Challenges Faced

One challenge during development was ensuring that patient data was entered correctly before being processed by the machine learning model. Input validation was implemented to prevent invalid values and improve prediction reliability.

---

## Author

=======
## Overview
This project is a Health Prediction Application developed using Python Flask, SQLite, and Machine Learning.

The application allows users to:
- Add patient records
- View patient records
- Edit patient records
- Delete patient records
- Predict possible health conditions based on blood test results

## Technologies Used
- Python
- Flask
- SQLite
- HTML/CSS
- Bootstrap
- Scikit-learn

## Features
- CRUD Operations
- Data Validation
- Machine Learning Prediction
- Responsive User Interface
- Persistent Database Storage

## How to Run

### Install Dependencies
pip install -r requirements.txt

### Run Application
python app.py

## Author
>>>>>>> 6ee80e8b73787e038d2e2caaa4fdf872e2ca3422
Vaishnavi Sultanpur
