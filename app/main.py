from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import engine, Base, get_db
from . import models
from .models import User
from .auth import router as auth_router

app = FastAPI()

# 🔥 THIS LINE WAS MISSINGpip show streamlit
app.include_router(auth_router)

@app.post("/create-user")
def create_user(email: str, name: str, db: Session = Depends(get_db)):
    new_user = User(email=email, name=name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created", "user_id": new_user.id}

Base.metadata.create_all(bind=engine)
from .calendar import router as calendar_router
app.include_router(calendar_router)

@app.get("/")
def root():
    return {"status": "Backend running successfully"}