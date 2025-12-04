from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os

from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

AsyncIOMotorClient(MONGO_URI)
client = AsyncIOMotorClient(MONGO_URI)
db = client["Anandeuron"]
euron_data = db["euronanand_coll"]

app = FastAPI()

class eurondata(BaseModel):
    name: str
    phone : int
    city : str
    course :str
def serialize_doc(doc):
    doc["_id"] = str(doc["_id"])
    return doc

@app.post("/euron/insert")
async def euron_data_insert_helper(data:eurondata):
    result = await euron_data.insert_one(data.model_dump())
    return {"message":"data inserted successfully"}


@app.get("/euron/all")
async def get_all_euron_data():
    cursor = euron_data.find({})
    results = []
    async for document in cursor:
        results.append(serialize_doc(document))
    return results