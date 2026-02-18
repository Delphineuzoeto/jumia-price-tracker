import requests
from bs4 import BeautifulSoup
import re

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def scrape_jumia_gadget(url):
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract product title
        title_tag = soup.select_one('h1')
        title = title_tag.get_text(strip=True) if title_tag else 'N/A'

        # Extract price
        price_tag = soup.find('span', string=lambda text: text and '₦' in text)
        price = price_tag.get_text(strip=True) if price_tag else 'N/A'

        # Extract stock
        stock_tag = soup.find(string=re.compile(r'\d+\s+units?\s+left', re.IGNORECASE))
        if stock_tag:
            stock_text = stock_tag.strip()
            in_stock = True
            match = re.search(r'(\d+)', stock_text)
            units_left = int(match.group(1)) if match else None
        else:
            stock_text = "in stock"
            units_left = None

        return title, price, stock_text, in_stock, units_left

    except Exception as e:
        print(f"Error scraping Jumia: {e}")
        return None, None, None, None, None


if __name__ == "__main__":
    url = "https://www.jumia.com.ng/spark-40pro-6.67-8gb-ram256gb-rom-android-15-black-plus-free-tecno-buds-4-air-tecno-mpg11699373.html"
    title, price, stock_text, in_stock, units_left = scrape_jumia_gadget(url)
    print(f"Title:      {title}")
    print(f"Price:      {price}")
    print(f"In Stock:   {in_stock}")
    print(f"Stock Text: {stock_text}")
    print(f"Units Left: {units_left}")