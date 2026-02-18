import gspread
from oauth2client.service_account import ServiceAccountCredentials
from retail_on_jumia import scrape_jumia_gadget
from datetime import datetime

# google sheets setup
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive" 
]
creds = ServiceAccountCredentials.from_json_keyfile_name('creds.json', scope)
client = gspread.authorize(creds)
sheet = client.open("price-tracker-bot").sheet1

def main():
    rows = sheet.get_all_records()
    for idx, row in enumerate(rows, start=2):  # start=2 to account for header row
        url = row.get('product_url')
        if not url:
            print(f"No URL found in row {idx}, skipping.")
            continue

        if url:
            title, price, in_stock, units_left = scrape_jumia_gadget(url)
            sheet.update_cell(idx, 2, title)       # Column B: Title
            sheet.update_cell(idx, 3, price)       # Column C: Price
            sheet.update_cell(idx, 4, str(in_stock))  # Column D: Stock Text
            sheet.update_cell(idx, 5, str(units_left))  # Column E: In Stock (True/False)
            sheet.update_cell(idx, 6, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))  # F - last_checked
            sheet.update_cell(idx, 7, "")              # G - error
            print(f"Updated row {idx} for URL: {url}")
        else:
            print(f"No URL found in row {idx}")

if __name__ == "__main__":
    main()
    print(f"Bot started at {datetime.now()}")
   