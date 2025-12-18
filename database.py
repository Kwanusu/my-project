from pymongo import MongoClient
from bson.objectid import ObjectId
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read MongoDB URI from environment
MONGODB_URI = os.getenv("MONGODB_URI")
# MongoDB connection
client = MongoClient(MONGODB_URI)
db = client["tkinter_app"]
collection = db["products"]

def insert_product(name, price):
    """Create a new product document"""
    collection.insert_one({
        "name": name,
        "price": price
    })

def fetch_products():
    """Read all products"""
    return list(collection.find())

def update_product(product_id, name, price):
    """Update an existing product"""
    collection.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": {"name": name, "price": price}}
    )

def delete_product(product_id):
    """Delete a product"""
    collection.delete_one({"_id": ObjectId(product_id)})
