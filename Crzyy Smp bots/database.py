from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["bot_database"]

# Collections
guilds = db["guilds"]
warnings = db["warnings"]
levels = db["levels"]
logs = db["logs"]
economy = db["economy"]
shop = db["shop"]
guild_settings = db["guild_settings"]
reactions = db["reactions"]
