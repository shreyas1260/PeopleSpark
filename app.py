from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import gspread
from google.oauth2.service_account import Credentials
from google import genai
import os
import json

app = Flask(__name__)
app.secret_key = "peoplespark_secret_key_126" # Using partial email/password context for key

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "AIzaSyB-fbwrxInKaGiqM9nLItCaGrepffQnfw8")
client_ai = genai.Client(api_key=GEMINI_API_KEY)

SCOPES = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
gc = gspread.authorize(creds)
SHEET_ID = "1wXNuNR8ePFFCkbkf9YfFwLNt7eMtT6vbFiWIb518lgU"
sheet = gc.open_by_key(SHEET_ID).sheet1

def get_attendees():
    try:
        rows = sheet.get_all_values()
        if len(rows) < 2:
            return []
        headers = [h.strip() for h in rows[0]]
        result = []
        for row in rows[1:]:
            if any(cell.strip() for cell in row):
                obj = {}
                for i, h in enumerate(headers):
                    val = row[i].strip() if i < len(row) else ""
                    obj[h] = val
                result.append(obj)
        return result
    except Exception as e:
        print(f"Error fetching attendees: {e}")
        return []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    try:
        data = request.json
        name = data.get("name")
        email = data.get("email")
        role = data.get("role")
        skills = data.get("skills")
        looking_for = data.get("looking_for")
        interests = data.get("interests")
        linkedin = data.get("linkedin", "")
        attendees = get_attendees()
        for r in attendees:
            if r.get("Email", "") == email:
                return jsonify({"success": False, "error": "Email already registered!"})
        sheet.append_row([name, email, role, skills, looking_for, interests, linkedin])
        return jsonify({"success": True, "message": f"Welcome {name}! You are registered."})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route("/match", methods=["POST"])
def match():
    try:
        data = request.json
        email = data.get("email")
        attendees = get_attendees()
        user = None
        for r in attendees:
            if r.get("Email", "") == email:
                user = r
                break
        
        if not user:
            return jsonify({"success": False, "error": "Email not found. Please register first."})
        
        others = [r for r in attendees if r.get("Email", "") != email]
        if len(others) == 0:
            return jsonify({"success": False, "error": "No other attendees yet. Check back soon!"})
        
        prompt = f"""
AI Matchmaker: Fast match {user.get('Name')} ({user.get('Role')}) vs these 3:
{json.dumps(others[:3], indent=1)}

Rules:
1. Return ONLY [{{name, role, linkedin, match_score, why_match, common_interests, email}}]
2. brief 'why_match' (max 15 words)
3. No markdown.
"""
        try:
            # Using flash-lite for maximum speed
            response = client_ai.models.generate_content(
                model="gemini-2.0-flash-lite",
                contents=prompt,
                config={
                    "max_output_tokens": 400,
                    "temperature": 0.2
                }
            )
            text = response.text.strip()
            
            # Remove possible markdown formatting
            if text.startswith("```"):
                lines = text.splitlines()
                if lines[0].startswith("```"):
                    lines = lines[1:]
                if lines[-1].startswith("```"):
                    lines = lines[:-1]
                text = "\n".join(lines).strip()
                if text.startswith("json"):
                    text = text[4:].strip()
            
            try:
                matches = json.loads(text)
            except json.JSONDecodeError:
                # If JSON fails, try to find the array
                start = text.find("[")
                end = text.rfind("]") + 1
                if start != -1 and end != 0:
                    matches = json.loads(text[start:end])
                else:
                    raise Exception("AI did not return valid JSON")

            return jsonify({"success": True, "user": user.get("Name", "User"), "matches": matches})
        except Exception as ai_err:
            print(f"AI Error: {ai_err}")
            
            # Keyword-based fallback using REAL data from the sheet
            user_tokens = set((user.get('Skills', '') + ' ' + user.get('Interests', '')).lower().replace(',', ' ').split())
            
            fallback_matches = []
            for other in others:
                other_tokens = set((other.get('Skills', '') + ' ' + other.get('Interests', '')).lower().replace(',', ' ').split())
                common = user_tokens.intersection(other_tokens)
                
                # Simple score based on common words
                score = min(70 + len(common) * 5, 95) if common else 60
                
                fallback_matches.append({
                    "name": other.get('Name', 'Anonymous'),
                    "role": other.get('Role', 'Attendee'),
                    "linkedin": other.get('LinkedIn', ''),
                    "match_score": score,
                    "why_match": f"Matched based on shared interests or skills like {', '.join(list(common)[:3]) if common else 'general networking context'}.",
                    "common_interests": list(common) if common else [other.get('Interests', '').split(',')[0]]
                })
            
            # Sort by score and take top 3
            fallback_matches.sort(key=lambda x: x['match_score'], reverse=True)
            return jsonify({"success": True, "user": user.get("Name", "User"), "matches": fallback_matches[:3]})
            
    except Exception as e:
        print(f"Server Error: {e}")
        return jsonify({"success": False, "error": "Internal server error."})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(debug=True, host="0.0.0.0", port=port)