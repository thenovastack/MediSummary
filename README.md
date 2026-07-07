# 🩺 MediSummary AI

> AI-powered medical report summarizer that analyzes laboratory reports and provides easy-to-understand summaries, key findings, recommendations, and suggested next steps using Google Gemini AI.

---

## 📌 Overview

MediSummary AI is a lightweight healthcare web application that helps users understand their medical reports in simple language. Users can upload a laboratory report (PDF), and the application extracts the text, analyzes it using Google Gemini AI, and generates a structured medical summary.

> **Note:** This application is intended for educational purposes and should not be used as a replacement for professional medical advice.

---

## ✨ Features

- 📄 Upload medical reports (PDF)
- 🤖 AI-powered report analysis using Google Gemini
- 📝 Plain-language medical summary
- 🔍 Key findings extraction
- 💡 Recommended next steps
- 👨‍⚕️ Suggested doctor to consult
- ⚠️ Severity assessment
- 💻 Professional and responsive user interface
- 🚫 No login required

---

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask
- Flask-CORS
- pdfplumber

### AI
- Google Gemini API

---

## 📂 Project Structure

```
MediSummary
│
├── frontend
│   ├── assets
│   ├── pages
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend
│   ├── prompts
│   ├── services
│   ├── app.py
│   ├── requirements.txt
│   └── .env
│
├── uploads
│
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/thenovastack/MediSummary.git
```

Go into the project folder

```bash
cd MediSummary
```

---

### Install Python packages

```bash
cd backend

pip install -r requirements.txt
```

---

### Create a `.env` file

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

### Run the backend

```bash
python app.py
```

Backend runs on:

```
http://127.0.0.1:5000
```

---

### Run the frontend

Open the **frontend** folder using VS Code and start **Live Server**.

---

## 🚀 How It Works

```
Upload Medical Report
          │
          ▼
Extract Text using pdfplumber
          │
          ▼
Send to Google Gemini AI
          │
          ▼
Generate Structured Medical Summary
          │
          ▼
Display Results
```

---

## 📷 Screenshots

### Home Page

*(Add screenshot here)*

### AI Analysis Result

*(Add screenshot here)*

---

## 🔮 Future Improvements

- Drag & Drop Upload
- Image (JPG/PNG) Report Support
- OCR for scanned reports
- Health Score Dashboard
- Dark Mode
- Download Summary as PDF
- Medical History Tracking
- Multi-language Support

---

## ⚠️ Disclaimer

This application is intended for educational and demonstration purposes only.

The AI-generated summary should **not** be considered a medical diagnosis or a substitute for consultation with a qualified healthcare professional.

---

## 👨‍💻 Author

**Samuel Paul Thoppil**

BCA Student | Frontend & Python Developer

GitHub: https://github.com/thenovastack

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
