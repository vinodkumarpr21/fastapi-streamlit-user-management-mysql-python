from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
DB_URL = os.getenv("DATABASE_URL")

engine = create_engine(DB_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# Define User table
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)


Base.metadata.create_all(bind=engine)

app = FastAPI()


# Pydantic Models

class UserCreate(BaseModel):
    name: str
    email: str

class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None


# Endpoints

# GET all users

@app.get("/users")
def get_users():
    session = SessionLocal()
    users = session.query(User).all()
    session.close()
    return users

# ADD user

@app.post("/users")
def add_user(user: UserCreate):
    session = SessionLocal()
    new_user = User(name=user.name, email=user.email)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    session.close()
    return {"msg": "User added", "user": {"id": new_user.id, "name": new_user.name, "email": new_user.email}}



# UPDATE user

@app.put("/users/{user_id}")
def update_user(user_id: int, updated_data: UserUpdate):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()

    if not user:
        session.close()
        raise HTTPException(status_code=404, detail="User not found")

    # Update only provided fields
    if updated_data.name:
        user.name = updated_data.name
    if updated_data.email:
        user.email = updated_data.email

    session.commit()
    session.refresh(user)
    session.close()

    return {
        "msg": "User updated successfully",
        "user": {"id": user.id, "name": user.name, "email": user.email},
    }

# DELETE user

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()

    if not user:
        session.close()
        raise HTTPException(status_code=404, detail="User not found")

    session.delete(user)
    session.commit()
    session.close()
    return {"msg": f"User with id {user_id} deleted successfully"}


