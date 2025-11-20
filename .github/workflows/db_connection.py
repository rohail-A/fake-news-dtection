# db_connection.py
from pymongo import MongoClient
import os

# Get URI from environment variable (safer for GitHub)
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")

client = MongoClient(MONGODB_URI)

# change names as you like
db = client["ml_project"]
train_collection = db["train_data"]
pred_collection = db["predictions"]
