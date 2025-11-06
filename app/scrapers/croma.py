import requests
from bs4 import BeautifulSoup

def fetch_croma_price(query):
    base_url = "https://www.croma.com/search"
    params = {"text": query.replace(" ", "+")}
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        response = requests.get(base_url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        product = soup.select_one(".product-title a")
        price = soup.select_one(".amount")

        if product and price:
            title = product.text.strip()
            link = "https://www.croma.com" + product.get("href")
            price_value = price.text.strip().replace("₹", "").replace(",", "")

            return {
                "site": "Croma",
                "title": title,
                "price": float(price_value),
                "link": link
            }
    except Exception as e:
        print("Croma Scraper Error:", e)
    return None

def fetch_croma_price(query: str):
    return {
        "website": "croma",
        "price": "₹70,499",
        "link": f"https://www.croma.in/s?k={query.replace(' ', '+')}"
    }
