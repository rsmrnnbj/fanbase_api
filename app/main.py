from fastapi import FastAPI, Depends
from sqlmodel import Session, select, SQLModel
from app.database import engine
from app.models.Characters import Characters
from app.models.Actors import Actors
from app.dependencies import get_session

app = FastAPI(title="Barbie Diamond Castle API")

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.get("/")
def home():
    return {"message": "Welcome to the Diamond Castle API! Use /characters or /actors to see the lists."}

@app.get("/characters")
def get_characters(session: Session = Depends(get_session)):
    statement = select(Characters)
    results = session.exec(statement).all()
    return results

@app.get("/actors")
def get_actors(session: Session = Depends(get_session)):
    statement = select(Actors)
    results = session.exec(statement).all()
    return results