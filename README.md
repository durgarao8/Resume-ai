# 📄 Resume.AI — Hackathon Project

An AI-powered resume generator built with **Streamlit + Claude AI**.  
Users fill in their details → Claude crafts a polished resume → Download as **PDF or HTML**.

---

## 🚀 Quick Start

### 1. Clone / unzip the project
```bash
cd resume_ai
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your Anthropic API key
```bash
# macOS / Linux
export ANTHROPIC_API_KEY="sk-ant-..."

# Windows (Command Prompt)
set ANTHROPIC_API_KEY=sk-ant-...
```
Get a free API key at: https://console.anthropic.com

### 4. Run the app
```bash
streamlit run app.py
```
The app opens at **http://localhost:8501** 🎉

---

## 📁 Project Structure
```
resume_ai/
├── app.py              # Main Streamlit app (UI + API call)
├── pdf_generator.py    # ReportLab PDF resume builder
├── html_generator.py   # Beautiful HTML resume template
├── requirements.txt    # Python dependencies
└── README.md
```

## 🧠 How It Works
1. User fills in the form (name, experience, skills, etc.)
2. Data is sent to **Claude AI** which enhances bullets, writes the summary, and returns structured JSON
3. The JSON is rendered into a **PDF** (via ReportLab) and **HTML** (custom template)
4. User downloads both files

## ✨ Features
- 🤖 AI-enhanced bullet points & professional summary
- 🎨 4 resume styles: Professional / Creative / Minimalist / ATS-Optimized
- 📥 Download as PDF
- 🌐 Download as HTML (print-ready)
- 📋 Live preview inside the app

## 🏆 Hackathon Tips
- You can swap `claude-opus-4-5` for `claude-haiku-3-5` in `app.py` for faster/cheaper generation
- Add a "LinkedIn Import" feature for bonus points
- Deploy to Streamlit Cloud (free) for a live demo URL
