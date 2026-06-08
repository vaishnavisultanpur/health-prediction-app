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

Give only a short medical observation in maximum 2 sentences.
Do not use headings, bullet points, markdown, or formatting.
Mention any health risk briefly if values are abnormal.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=60
    )

    return response.choices[0].message.content
