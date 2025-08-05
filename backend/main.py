from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
import random

app = FastAPI()

# Allow CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/usage")
def get_usage():
    # Simulated data
    data = {
        "usage_today": random.randint(100, 200),
        "usage_yesterday": random.randint(90, 180),
        "alerts": random.choice(["Normal", "High usage detected!"]),
    }
    return data
