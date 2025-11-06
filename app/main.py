from fastapi import FastAPI
from app.routes import product

app = FastAPI(title="Comparely API")

app.include_router(product.router, prefix="/api/products")

@app.get("/")
def home():
    return {"message": "Welcome to Comparely API 🚀"}
