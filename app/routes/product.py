from fastapi import APIRouter

router = APIRouter()

@router.get("/search")
def search_product(q: str):
    # Dummy response (we'll add scraper later)
    return {
        "query": q,
        "results": [
            {"site": "Amazon", "price": 129999, "link": "https://amazon.in"},
            {"site": "Flipkart", "price": 128999, "link": "https://flipkart.com"}
        ]
    }
