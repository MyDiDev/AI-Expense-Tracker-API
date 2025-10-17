from pymongo import MongoClient
from .secret import DATABASE_URL

CONN = MongoClient(DATABASE_URL)
DB = CONN["expensetracker"]
USERS_COLLECTION = DB["users"]
EXPENSES_COLLECTION = DB["expenses"]
