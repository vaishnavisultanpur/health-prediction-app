# Health Prediction Application

## Project Overview

The Health Prediction Application is a web-based healthcare management system developed using Flask, SQLite, Machine Learning, and Generative AI.

The application allows users to:

* Create patient records
* View patient records
* Update patient records
* Delete patient records
* Predict a patient's health condition using a Machine Learning model
* Generate AI-powered medical observations based on the prediction

This project demonstrates CRUD operations, database management, Machine Learning integration, API integration, and server-side validation.

---

## Features

### Patient Management

* Add new patient records
* View all patient records
* Update existing patient information
* Delete patient records

### Machine Learning Prediction

* Uses a trained Random Forest Classifier
* Accepts:

  * Glucose
  * Haemoglobin
  * Cholesterol
* Predicts the patient's health condition

### AI-Generated Medical Remarks

* Uses the Groq API with the Llama 3.3 model
* Receives:

  * ML prediction
  * Blood test values
* Generates a short human-readable medical observation

### Input Validation

* Email validation
* Date of birth validation
* Numeric value validation
* Error handling for invalid inputs

---

## Technologies Used

### Backend

* Python
* Flask
* Flask-SQLAlchemy

### Database

* SQLite

### Frontend

* HTML
* CSS
* Bootstrap 5

### Machine Learning

* Scikit-learn
* Random Forest Classifier
* Joblib

### AI Integration

* Groq API
* Llama 3.3 70B Versatile

---

## Project Structure

```text
health-prediction-app/
│
├── __pycache__/
├── instance/
│   └── database.db
│
├── models/
│   └── health_model.pkl
│
├── static/
│   └── style.css
│
├── templates/
│   ├── add_patient.html
│   ├── edit_patient.html
│   └── index.html
│
├── venv/
├── .env
├── .gitignore
├── ai_service.py
├── app.py
├── ml_model.py
├── model.py
├── README.md
├── requirements.txt
└── train_model.py
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/vaishnavisultanpur/health-prediction-app.git

cd health-prediction-app
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a file named:

```text
.env
```

Add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key_here
```

### 6. Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## Application Workflow

### Step 1

The user enters:

* Full Name
* Date of Birth
* Email
* Glucose
* Haemoglobin
* Cholesterol

### Step 2

The application validates:

* Email format
* Date of birth
* Numeric health values

### Step 3

The validated health parameters are passed to the trained Random Forest Machine Learning model.

### Step 4

The ML model predicts the patient's health condition.

### Step 5

The ML prediction and patient health values are sent to the Groq AI model.

### Step 6

The AI generates a short medical observation based on the ML prediction.

### Step 7

The complete patient record, prediction, and AI remark are stored in the SQLite database.

---

## Machine Learning Model

### Algorithm Used

Random Forest Classifier

### Input Features

* Glucose
* Haemoglobin
* Cholesterol

### Output

Predicted health condition.

### Why Random Forest?

* Good prediction accuracy
* Handles structured healthcare data effectively
* Resistant to overfitting
* Easy to train and deploy

---

## AI Integration

The project integrates the Groq API to generate natural language medical observations.

### AI Input

* Machine Learning prediction
* Glucose value
* Haemoglobin value
* Cholesterol value

### AI Output

A short human-readable health remark.

### Example

**ML Prediction:**

```
Critical
```

**AI Remark:**

```
The ML model predicts a high health risk due to abnormal blood values. Medical evaluation is recommended.
```

---

## CRUD Operations

### Create

Add a new patient record.

The application:

* Validates input
* Performs ML prediction
* Generates AI remark
* Stores data in SQLite

### Read

Display all patient records stored in the database.

### Update

Modify existing patient information.

The application recalculates:

* ML prediction
* AI-generated remark

Then updates the database record.

### Delete

Remove a patient record from the database.

---

## Validation Rules

### Email Validation

Only valid email formats are accepted.

Example:

```
user@example.com
```

---

### Date Validation

* Date of birth cannot be empty.
* Future dates are not allowed.
* Invalid calendar dates are rejected.

---

### Numeric Validation

The following fields must contain numeric values:

* Glucose
* Haemoglobin
* Cholesterol

---

## Database

The application uses SQLite with SQLAlchemy ORM.

Patient fields:

* ID
* Full Name
* Date of Birth
* Email
* Glucose
* Haemoglobin
* Cholesterol
* Prediction
* Remarks

---

## Future Improvements

* User authentication
* Role-based access control
* Dashboard analytics
* Advanced disease prediction
* Cloud database support
* PDF medical report generation
* REST API support

---

## Author

**Vaishnavi Sultanpur**

Junior AI/ML Developer Project Submission

---

## License

This project is developed for educational and assessment purposes only.


