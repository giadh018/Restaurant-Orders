from pymongo import MongoClient
from bson import ObjectId
from bson.errors import InvalidId

client = MongoClient(
    "mongodb://localhost:27017/",
    serverSelectionTimeoutMS=5000
)

db = client["restaurant_orders"]


def read_id(prompt):
    try:
        return ObjectId(input(prompt).strip())
    except InvalidId:
        print("Invalid ID.")
        return None