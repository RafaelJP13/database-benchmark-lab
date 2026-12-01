from fastapi import FastAPI
from app.routes import customers

app = FastAPI(
    title="MySQL Performance Lab",
    description="API for testing database query performance"
)

app.include_router(customers.router)


@app.get("/")
def health_check():
    return {"status": "online"}