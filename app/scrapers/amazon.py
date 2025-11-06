
import requests
from bs4 import BeautifulSoup

def fetch_amazon_price(query):
    base_url = "https://www.amazon.in/s"
    params = {"k": query.replace(" ", "+")}
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    }

    try:
        response = requests.get(base_url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        product = soup.select_one(".s-main-slot .s-result-item h2 a")
        price = soup.select_one(".a-price-whole")

        if product and price:
            title = product.text.strip()
            link = "https://www.amazon.in" + product.get("href")
            price_value = price.text.strip().replace(",", "")

            return {
                "site": "Amazon",
                "title": title,
                "price": float(price_value),
                "link": link
            }
    except Exception as e:
        print("Amazon Scraper Error:", e)
    return None

def fetch_amazon_price(query: str):
    return {
        "website": "Amazon",
        "price": "₹70,499",
        "link": f"https://www.amazon.in/s?k={query.replace(' ', '+')}"
    }


