import os
import certifi
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "hrms_lite")

# Use certifi CA bundle for SSL and set TLS options for cloud deployments
client = MongoClient(
    MONGO_URI,
    tls=True,
    tlsCAFile=certifi.where(),
    tlsAllowInvalidCertificates=False,
)
db = client[DATABASE_NAME]

# Collections
employees_collection = db["employees"]
attendance_collection = db["attendance"]
