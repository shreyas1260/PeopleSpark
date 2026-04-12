# ⚡ PeopleSpark — AI Event Networking Matcher

> Find your perfect connection at any physical event using the power of AI.

## 🎯 Chosen Vertical
**Physical Event Experience**

## 💡 What is PeopleSpark?
PeopleSpark is an AI-powered networking assistant designed for physical events like hackathons, conferences, and college fests. Attendees register their profile, and the Gemini AI instantly finds their top 3 best-matched connections based on skills, interests, and goals.

## 🔧 Tech Stack
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python Flask
- **AI:** Google Gemini 1.5 Flash
- **Database:** Google Sheets API
- **Deploy:** Google Cloud Run

## 🚀 How It Works
1. Attendee fills out a registration form (name, role, skills, interests, goals)
2. Data is saved to Google Sheets
3. Attendee enters their email to find matches
4. Gemini AI analyzes all attendees and returns top 3 matches with:
   - Match score (%)
   - Why they match
   - Common interests
   - LinkedIn link to connect

## 📁 Project Structure
```
PeopleSpark/
├── app.py              # Flask backend
├── requirements.txt    # Dependencies
├── Dockerfile          # Cloud Run deployment
├── credentials.json    # Google Service Account (not committed)
├── .env                # Environment variables (not committed)
├── templates/
│   └── index.html      # Main UI
└── static/
    └── style.css       # Styles
```

## ⚙️ Setup & Run Locally
```bash
pip install -r requirements.txt
python app.py
```

## 🌐 Deployment
Deployed on Google Cloud Run.

## 🔒 Assumptions
- Each attendee registers with a unique email
- Google Sheets acts as a lightweight event database
- Gemini API handles all matching logic intelligently