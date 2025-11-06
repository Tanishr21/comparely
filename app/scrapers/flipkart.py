import requests
from bs4 import BeautifulSoup

def fetch_flipkart_price(query):
    base_url = "https://www.flipkart.com/search"
    params = {"q": query.replace(" ", "+")}
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(base_url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        product = soup.select_one("a.s1Q9rs, a.IRpwTa, a._1fQZEK")
        price = soup.select_one("div._30jeq3")

        if product and price:
            title = product.text.strip()
            link = "https://www.flipkart.com" + product.get("href")
            price_value = price.text.strip().replace("₹", "").replace(",", "")

            return {
                "site": "Flipkart",
                "title": title,
                "price": float(price_value),
                "link": link
            }
    except Exception as e:
        print("Flipkart Scraper Error:", e)
    return None

def fetch_flipkart_price(query: str):
    return {
        "website": "Flipkart",
        "price": "₹70,499",
        "link": f"https://www.Flipkart.in/s?k={query.replace(' ', '+')}"
    }
