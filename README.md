# Growthzi Backend Assignment

This is a Flask-based backend project developed as part of the Growthzi Backend Developer Assignment. It includes:

- Resume parsing from PDF/DOCX files
- Translation (English to Arabic/Bengali using offline Argos Translate)
- Currency conversion (mock or real-time logic as per setup)
---

#Requirements
- Python 3.10+
- pip


To install required packages, run:


pip install -r requirements.txt
yaml
Copy
Edit
-
#How to Run the Project

Make sure you are in the project folder, then run:

python app.py

yaml
Copy
Edit

The server will start on `http://127.0.0.1:5000`

---

#Available API Endpoints

#1. Resume Upload and Parsing
*POST* `/upload-resume`  
*Body*: `form-data` with file (PDF or DOCX)  
*Returns*: JSON with parsed sections – name, about, skills, experience, education.

---

#2. Translate Text  
**POST** `/translate`  
**JSON Body**:
```json
{
  "text": "Your text here",
  "target_language": "ar" or "bn"
}
Returns: Translated text using offline Argos Translate.

3. Currency Conversion
POST /convert-currency
JSON Body:

json
Copy
Edit
{
  "amount": 100,
  "from_currency": "USD",
  "to_currency": "INR"
}
Returns: Converted amount (mock or actual as per your logic).
Testing the APIs
You can test the APIs using Postman.
Make sure to use the correct HTTP methods and headers.

If needed, import the Postman collection (JSON) file attached in the repository.

