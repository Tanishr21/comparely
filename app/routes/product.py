from fastapi import APIRouter
from app.scrapers.amazon import fetch_amazon_price
from app.scrapers.flipkart import fetch_flipkart_price
from app.scrapers.croma import fetch_croma_price

router = APIRouter(prefix="/product", tags=["Product"])

@router.get("/search")
def search_product(q: str):
    amazon = fetch_amazon_price(q)
    flipkart = fetch_flipkart_price(q)
    croma = fetch_croma_price(q)

    results = [r for r in [amazon, flipkart, croma] if r]
    results = sorted(results, key=lambda x: float(x["price"].replace("₹", "").replace(",", "")))

    return {"query": q, "results": results}
