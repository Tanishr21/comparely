from fastapi import FastAPI
from app.routes import product

app = FastAPI(
    title="Comparely API",
    description="A simple API to compare product prices across e-commerce sites",
    version="1.0"
)

# Include the router
app.include_router(product.router)

@app.get("/")
def root():
    return {"message": "Welcome to Comparely API"}
