from pymongo import MongoClient 
# MongoClientis a class

def get_db():
    client=MongoClient("mongodb://localhost:27017/")
    db=client["library"]
    return db