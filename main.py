from fastapi import FastAPI
from routes import router

app = FastAPI(
    title="Inventory API",
    description="REST API for inventory management."
)

app.include_router(router)