import os

from pymongo import MongoClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "shopzone")

client = MongoClient(MONGO_URI)
db = client[MONGO_DB_NAME]

INITIAL_PRODUCTS = [
    {
        "id": 1,
        "name": "iPhone 15 Pro",
        "price": 129999,
        "category": "Electronics",
        "image": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab",
    },
    {
        "id": 2,
        "name": "Nike Air Max",
        "price": 8999,
        "category": "Shoes",
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff",
    },
    {
        "id": 3,
        "name": "Smart Watch",
        "price": 4999,
        "category": "Electronics",
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30",
    },
    {
        "id": 4,
        "name": "Fashion Jacket",
        "price": 2499,
        "category": "Fashion",
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab",
    },
    {
        "id": 5,
        "name": "Gaming Headset",
        "price": 2999,
        "category": "Electronics",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e",
    },
    {
        "id": 6,
        "name": "Running Shoes",
        "price": 3999,
        "category": "Shoes",
        "image": "https://images.unsplash.com/photo-1460353581641-37baddab0fa2",
    },
]


def seed_products():
    products_collection = db["products"]
    if products_collection.count_documents({}) == 0:
        products_collection.insert_many(INITIAL_PRODUCTS)


def clean_document(doc):
    if not doc:
        return {}
    doc.pop("_id", None)
    return doc
