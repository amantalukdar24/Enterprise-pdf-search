from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client.enterprise_pdf

tables_collection = db.tables
images_collection = db.images
