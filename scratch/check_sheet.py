import gspread
from google.oauth2.service_account import Credentials
import os
from dotenv import load_dotenv

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
gc = gspread.authorize(creds)
SHEET_ID = "1wXNuNR8ePFFCkbkf9YfFwLNt7eMtT6vbFiWIb518lgU"
sheet = gc.open_by_key(SHEET_ID).sheet1

rows = sheet.get_all_values()
for row in rows:
    print(row)
