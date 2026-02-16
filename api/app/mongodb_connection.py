from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import os
from prudocer import KafkaService
producer = KafkaService()

host = os.getenv('HOST')
port = os.getenv('PORT')
user = os.getenv('USER')
password = os.getenv('PASSWORD')
uri = f"mongodb://{user}:{password}@{host}:{port}"
print(uri)

class MongoDbService:
    def __init__(self):
        self.client = None
        self.db = None
        self.colletion = None
    def conect(self):
        try:
            self.client = MongoClient(uri)
            self.client.admin.command('ping')   
            print('connection') 
        except ConnectionFailure as e:
            raise str(e)
        
    def creat_collection(self):
        self.db = self.client['pizza_db']
        self.colletion = self.db['pizza_collection']
        return self.colletion  

    def insert_one_preparing(self, data: list):
        for item in data:
            item['status'] = 'PREPARING'
            self.colletion.insert_one(item)
            producer.send_to_kafka(item)
