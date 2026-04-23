from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from app.models.Actors import Actors
from app.dependencies import get_session

router = APIRouter(prefix="/actors", tags=["Actors"])

@router.post("/", response_model=Actors)
def create_actor(actor: Actors, session: Session = Depends(get_session)):
    session.add(actor)
    session.commit()
    session.refresh(actor)
    return actor

@router.get("/")
def get_all_actors(session: Session = Depends(get_session)):
    statement = select(Actors)
    results = session.exec(statement).all()
    return results

@router.get("/{name}")
def get_actor_by_name(name: str, session: Session = Depends(get_session)):
    # This searches the 'name' column in your Actors table
    statement = select(Actors).where(Actors.name == name)
    actor = session.exec(statement).first()
    
    if not actor:
        raise HTTPException(status_code=404, detail="Voice actor not found.")
    
    return actor