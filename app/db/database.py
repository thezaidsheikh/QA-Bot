import os
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv

load_dotenv()
uri = os.getenv("MONGODB_URI")

client = None
db = None

# Initialize the database connection
def initialize_database():
    """Initializes the global MongoDB client and database connection."""
    global client, db
    if client is None or db is None:
        try:
            # Create MongoClient with comprehensive SSL/TLS settings for MongoDB Atlas
            client = MongoClient(uri)
            db = client["qna_vector"]
            print("Database connection initialized successfully.")
        except ConnectionFailure as e:
            print(f"Could not connect to MongoDB: {e}")
            raise
        except Exception as e:
            print(f"Unexpected error connecting to MongoDB: {e}")
            raise
    return db
    
# Close the database connection
def close_database_connection():
    if client:
        client.close()
        print("Database connection closed.")
