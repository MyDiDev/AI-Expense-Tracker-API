from pymongo import MongoClient
from secret import DATABASE_URL

def get_connection(connection_string:str=DATABASE_URL):
    return MongoClient(connection_string)

def get_collection(collection_name:str):
    try:
        if not collection_name:
            raise Exception("Invalid collection name")
        conn = get_connection()
        db = conn["ExpenseTracker"]
        collection = db[collection_name]
        return collection
    except Exception as ex:
        print("[!] - Exception ocurred: {}".format(ex))
        return None
