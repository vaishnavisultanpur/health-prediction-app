from groq import Groq

client = Groq(api_key="YOUR_GROQ_API_KEY")

def generate_remark(glucose, haemoglobin, cholesterol):

    prompt = f"""
    Patient blood test results:
    - Glucose: {glucose} mg/dL
    - Haemoglobin: {haemoglobin} g/dL
    - Cholesterol: {cholesterol} mg/dL

    Give a short medical observation in 2 sentences.
    Mention any health risks if values are abnormal.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100
    )

    return response.choices[0].message.content