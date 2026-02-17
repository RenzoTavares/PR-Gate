from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Dict

app = FastAPI(title="User Registration API")

fake_db: Dict[str, dict] = {}

class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=20, description="Username must be between 3 and 20 characters")
    email: str
    age: int = Field(..., ge=18, description="User must be at least 18 years old")

class UserResponse(BaseModel):
    username: str
    email: str
    age: int

@app.get("/", tags=["Health Check"])
def read_root():
    return {"status": "API is working!"}

@app.post("/register", response_model=UserResponse, status_code=201, tags=["Users"])
def create_user(user: User):
    if user.username in fake_db:
        raise HTTPException(status_code=409, detail="Username already exists")
    
    fake_db[user.username] = user.model_dump()
    return user

@app.get("/users/{username}", response_model=UserResponse, tags=["Users"])
def get_user(username: str):
    if username not in fake_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    return fake_db[username]

@app.get("/users", response_model=List[UserResponse], tags=["Users"])
def get_users(
    limit: int = Query(10, gt=0, description="Number of users to return"), 
    skip: int = Query(0, ge=0, description="Number of users to skip")
):
    users = list(fake_db.values())
    return users[skip : skip + limit]

@app.get("/secret")
def secret_route():
    return {"message": "I am a secret with no tests!"}