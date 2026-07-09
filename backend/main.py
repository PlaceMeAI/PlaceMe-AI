from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
from urllib.parse import quote_plus

load_dotenv()

app = FastAPI(title="PlaceMe AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)



mongo_uri = os.getenv("MONGODB_URI")
client = AsyncIOMotorClient(mongo_uri)


@app.get("/")
def root():
    return {"message": "PlaceMe AI Backend Running"}

@app.get("/health")
async def health():
    try:
        await client.admin.command("ping")
        return {"status": "ok", "mongodb": "connected"}
    except Exception as e:
        return {"status": "error", "mongodb": str(e)}
    
