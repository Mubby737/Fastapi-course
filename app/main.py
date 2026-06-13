from fastapi import FastAPI, HTTPException, Response, status, Depends
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional, List       
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
from .config import Settings
from fastapi.middleware.cors import CORSMiddleware


from app import models
from .import schemas
from datetime import datetime
import time
from sqlalchemy.orm import Session  
from .database import engine, get_db
from .import models
from .models import Post
from .routers import post, user, auth, votes 


#models.Base.metadata.create_all(bind=engine)
app = FastAPI() 
origins = ["*"]  # Replace with your allowed origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(votes.router)
@app.get("/")
def root():    
    return {"message": "welcome to my appppi"}



