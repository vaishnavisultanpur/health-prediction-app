import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_remark(prediction, glucose, haemoglobin, cholesterol):

    prompt = f"""
    ML Prediction: {prediction}

    Patient blood test results:
    - Glucose: {glucose} mg/dL
    - Haemoglobin: {haemoglobin} g/dL
    - Cholesterol: {cholesterol} mg/dL

    Explain the ML prediction in simple language and mention possible health risks.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100
    )

    return response.choices[0].message.content

