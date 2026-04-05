from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
from models.game_model import Game

Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "PS Deals API running 🚀"}

@app.get("/all-games")
def get_games(db: Session = Depends(get_db)):
    games = db.query(Game).limit(20).all()
    return games if games else []