from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from app.models.Characters import Characters
from app.dependencies import get_session

router = APIRouter(prefix="/characters", tags=["Characters"])

@router.post("/", response_model=Characters)
def create_character(character: Characters, session: Session = Depends(get_session)):
    session.add(character)
    session.commit()
    session.refresh(character)
    return character


@router.get("/")
def get_all_characters(session: Session = Depends(get_session)):
    statement = select(Characters)
    results = session.exec(statement).all()
    return results


@router.get("/{name}")
def get_character_by_name(name: str, session: Session = Depends(get_session)):
    
    statement = select(Characters).where(Characters.name == name)
    character = session.exec(statement).first()
    
    if not character:
        raise HTTPException(status_code=404, detail="Character not found in the Diamond Castle!")
    
    return character

@router.put("/{character_id}", response_model=Characters)
def update_character(character_id: int, updated_data: Characters, session: Session = Depends(get_session)):
    # 1. Find the character in the database
    db_character = session.get(Characters, character_id)
    if not db_character:
        raise HTTPException(status_code=404, detail="Character not found")
    
    character_data = updated_data.model_dump(exclude_unset=True)
    for key, value in character_data.items():
        setattr(db_character, key, value)
    
    session.add(db_character)
    session.commit()
    session.refresh(db_character)
    return db_character

@router.get("/{char_id}")
def get_character(char_id: int, session: Session = Depends(get_session)):
    character = session.get(Characters, char_id)
    if not character:
        return {"error": "Character not found"}
    return character

@router.get("/{char_id}")
def get_character(char_id: int, session: Session = Depends(get_session)):
    character = session.get(Characters, char_id)
    if not character:
        return {"error": "Character not found"}
    return character