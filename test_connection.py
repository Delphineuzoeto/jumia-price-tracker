# test to confirm that both the connection to Google Sheets and the correct spreadsheet access are working as expected.

import gspread
from oauth2client.service_account import ServiceAccountCredentials

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name('creds.json', scope)
client = gspread.authorize(creds)

try:
    sheet = client.open("price-tracker-bot").sheet1
    print("✅ SUCCESS! Connected to 'price-tracker-bot'")
    sheet.update_acell('A1', 'Bot is here!')
    print("📝 Verified: Bot just wrote to cell A1.")
except Exception as e:
    print(f"❌ Connection failed: {e}")

#sheets your bot can see

# import gspread
# from oauth2client.service_account import ServiceAccountCredentials

# scope = [
#     "https://spreadsheets.google.com/feeds",
#     "https://www.googleapis.com/auth/drive"
# ]

# creds = ServiceAccountCredentials.from_json_keyfile_name('creds.json', scope)
# client = gspread.authorize(creds)

# # List all accessible spreadsheets
# all_sheets = client.openall()
# print("Sheets your bot can see:")
# for s in all_sheets:
#     print(f"  → '{s.title}'")