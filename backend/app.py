from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from services.pdf_reader import extract_text
from services.gemini_services import analyze_report

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "../uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return {
        "message": "MediSummary Backend Running"
    }


@app.route("/upload", methods=["POST"])
def upload():

    if "report" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["report"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)

    file.save(filepath)

    text = extract_text(filepath)

    analysis = analyze_report(text)

    return jsonify(analysis)


if __name__ == "__main__":
    app.run(debug=True)