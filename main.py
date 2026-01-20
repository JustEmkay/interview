from fastapi import FastAPI, Depends, HTTPException, status
import models, schemas
from database import engine, SessionLocal
from sqlalchemy.orm import Session

models.Base.metadata.create_all(bind= engine)

app= FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
    

@app.get("/")
def test():
    return {
        "message": "hello world"
    }
    
@app.post("/messages/", response_model= schemas.MessageResponse, status_code= status.HTTP_201_CREATED)
def create_message(message: schemas.MessageCreate, db: Session = Depends(get_db)):
    
    db_message = models.Messages(**message.model_dump())
    
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message