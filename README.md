# Health Prediction Application

## Project Overview

The Health Prediction Application is a web-based application developed using Flask, SQLite, Machine Learning, and AI integration. The application allows users to manage patient health records, predict health conditions based on medical parameters, and generate AI-powered health remarks.

This project demonstrates CRUD (Create, Read, Update, Delete) operations, Machine Learning integration, API integration, form validation, and database management.

---

## Features

### Patient Management

* Add new patient records
* View patient records
* Update patient information
* Delete patient records

### Health Prediction

* Predict health conditions using a Random Forest Machine Learning model
* Uses Glucose, Haemoglobin, and Cholesterol values as input

### AI-Generated Health Remarks

* Generates human-readable health summaries
* Uses GroqCloud API for AI-powered recommendations

### Validation

* Email format validation
* Date of birth validation
* Numeric field validation
* Error handling for invalid user inputs

---

## Technologies Used

### Backend

* Python
* Flask

### Database

* SQLite

### Frontend

* HTML
* CSS
* Bootstrap 5

### Machine Learning

* Scikit-learn
* Random Forest Classifier

### AI Integration

* GroqCloud API

---

## Project Structure

health-prediction-app/

│

├── app.py

├── model.py

├── train_model.py

├── health_model.pkl

├── database.db

│

├── templates/

│   ├── index.html

│   ├── add_patient.html

│   └── edit_patient.html

│

├── static/

│   └── style.css

│

├── requirements.txt

└── README.md

---

## Installation

### Clone Repository

git clone https://github.com/vaishnavisultanpur/health-prediction-app.git

cd health-prediction-app

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

---

## Run Application

python app.py

Open browser:

http://127.0.0.1:5000

---

## Machine Learning Model

The application uses a Random Forest Classifier trained on healthcare-related data.

Input Features:

* Glucose
* Haemoglobin
* Cholesterol

Output:

* Health prediction result

### Why Random Forest?

* Good prediction accuracy
* Handles structured healthcare data effectively
* Reduces overfitting
* Easy to train and deploy

---

## AI Integration

The application integrates with GroqCloud API to generate health remarks.

Workflow:

1. User enters patient data
2. Application collects health parameters
3. Data is sent to GroqCloud API
4. AI analyzes values
5. AI-generated remarks are returned
6. Remarks are stored and displayed

### Why GroqCloud?

* Fast AI responses
* Easy API integration
* Access to powerful language models
* Well-documented API
* Improves user experience

---

## CRUD Operations

### Create

Add a new patient record.

### Read

View all patient records.

### Update

Modify existing patient information.

### Delete

Remove patient records from the database.

---

## Validation Rules

### Email Validation

Only valid email formats are accepted.

### Date Validation

Invalid dates and future dates are rejected.

### Numeric Validation

Glucose, Haemoglobin, and Cholesterol must contain numeric values.

---

## Future Improvements

* User authentication
* Role-based access control
* Dashboard analytics
* Advanced disease prediction
* Cloud database integration
* Medical report export functionality

---

## Author

Vaishnavi Sultanpur

Junior AI/ML Developer Project Submission

---

## License

This project is developed for educational and assessment purposes.

