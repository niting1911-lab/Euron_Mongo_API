from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()
MongoURI = os.getenv("MongoURI")
client = AsyncIOMotorClient(MongoURI)
db = client["Euron"]
euron_data = db["euron_coll"]

app = FastAPI()

class pydantic_data(BaseModel):
    name : str
    phone :int
    course :str

@app.post("/euron/insert")
async def euron_data_insert_helper(data : pydantic_data):
    result = await euron_data.insert_one(data.dict())
    return str(result.inserted_id)


def euron_get_data_helper(doc):
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc



@app.get("/euron/getdata")
async def euron_get_data():
    data_list = []
    records = euron_data.find({})
    async for item in records:
        data_list.append(euron_get_data_helper(item))

    return data_list