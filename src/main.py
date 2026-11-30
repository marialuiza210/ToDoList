from fastapi import FastAPI, HTTPException
from .database import client
from pymongo.errors import ConnectionFailure, OperationFailure
import pymongo

app = FastAPI()

@app.get("/")
async def health_check():
    try:
        with pymongo.timeout(5): 
            #tenta enviar um 'ping' ao banco de dados
            await client.admin.command('ping')
            return {
                "status": "healthy",
                "database": "healthy",
                "message": "API ToDoList running"
            }
    except (ConnectionFailure, OperationFailure):
        return {
            "status": "unhealthy",
            "database": "unhealthy",
            "message": "Database is not responding,"
        }
                
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server errro: {str(e)}")
