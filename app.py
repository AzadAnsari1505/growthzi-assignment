from flask import Flask, jsonify, request
import requests 
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({  "messge":"Flask is working"})

@app.route('/uploadResume',  methods=["POST"])
def uploadResume():
    if 'file' not in request.files:
        return jsonify({"error" : "No Files Uplaoded"}), 400
    file = request.files['file']
    text = ""
    
    if file.filename.endswith(".pdf"):
        import pdfplumber  
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"  
    elif file.filename.endswith(".docx"):
        import docx
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text + '\n'
    else:
        return jsonify({"error" : " File format Not Supported"}), 400
    
    lines = text.split('\n')
    
    name = ""
    about = ""
    email = ""
    skills = []
    experience = ["XYZ Company - 1 Year"]
    education = ""
    
    for i in range(len(lines)):
        line = lines[i].lower()
        if "name" in line and name == "":
            name += line.split(':')[-1].strip()
            
        if "summary" in line and about == "":
            if i + 1 < len(lines):
                about += lines[i+1].strip()

        if "email" in line and email == "":
            email += line.split(':')[-1].strip()
                
    for i in range(len(lines)):
        if "skill" in lines[i].lower():
            for j in range(i+1, len(lines)):
                skill_line = lines[j].strip()
                if skill_line.startswith('-'):
                    skills.append(skill_line)
                else:
                    break

    for i in range(len(lines)):
        if "education" in lines[i].lower():
            for j in range(i+1, len(lines)):
                if 'experience' in lines[j].lower():
                    break
                education += lines[j].strip()
                
        
    portfolio_json = {
        "Hero" : {"name" : name},
        "about" : {"About" : about},
        "Contact" : {"Email" : email},
        "skills" : {"Skills" : skills},
        "experience" : {"Experience" : experience },
        "Education" : {"Education" : education}
    }
    return jsonify(portfolio_json)
    
@app.route('/translate', methods=['POST'])
def translate_text():
    try:
        data = request.get_json()
        text = data.get('q')
        target_lang = data.get('target')

        response = requests.post(
            "http://127.0.0.1:5001/translate",
            json={
                "q": text,
                "source": "auto",
                "target": target_lang,
                "format": "text"
            }
        )

        result = response.json()
        
        return jsonify({"translated_text": result["translatedText"]})
    
    except Exception as e:
        return jsonify({"error": str(e)})


base_price_usd= 20

conversion_data = {
    "US" : {"currency" : "USD", "rate" : 1},
    "IN" : {"currency" : "INR", "rate" : 80},
    "UK": {"currency": "GBP", "rate": 0.8},
    "EU": {"currency": "EUR", "rate": 0.9},
    "JP": {"currency": "JPY", "rate": 110}  
}

@app.route("/getValue", methods = ["GET"])

def get_currency():
    country = request.args.get('country', 'US').upper()
    
    data = conversion_data.get(country, conversion_data['US'])
    converted_price = base_price_usd * data['rate']
    
    return jsonify({
        "Product" : "Tshirt",
        "Price" : round(converted_price, 2),
        "Currency" : data['currency']
    })

if __name__ == "__main__":
    app.run(debug = True)