from fastapi import APIRouter, UploadFile, HTTPException
import json
import mongodb_connection

router = APIRouter()



@router.post('/uploadfile')
def get_file(file: UploadFile):
    try:    
        data = file.file.read()
        data = json.loads(data)
        connection = mongodb_connection.MongoDbService()
        connection.conect()
        connection.creat_collection()
        connection.insert_one_preparing(data=data)
        return {'massege': 'data save'}
    except HTTPException as e:
        return str(e)