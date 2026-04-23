from sqlmodel import SQLModel, Field
from typing import Optional

class Characters(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str       
    instrument: str  
    pet_name: str    
    role: str        
    actor_id: int    