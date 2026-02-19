from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.weather_alert import router as weather_router

app = FastAPI(title="AgriTech Weather Alert API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(weather_router)

@app.get("/")
def root():
    return {"message": "Weather Alert API is Running"}
