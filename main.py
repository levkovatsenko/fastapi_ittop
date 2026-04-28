from ctypes import windll

from fastapi import FastAPI
import database
import schemes
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


app = FastAPI()

async def get_db()-> AsyncSession:
    async with database.create_async_engine() as l:
        pass

@app.on_event('startup')
async def startup():
    await database .init_db()

@app.post('/students', response_model=schemes.Student)
async def add_new_student(student: schemes.StudentCreate, db:AsyncSession=Depends(get_db)):


@app.get('/')
async def root():
    return {'message': 'Hello world0'}

@app.get('/hello/{name}')
async def say_hello(name: str):
    return {'message': f'hello {name}'}

