from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"

client = MongoClient(MONGO_URI)
db = client["uk_population_tracker"]

def get_db():
    """Return the database instance."""

    return db

collection = db["snapshots"]