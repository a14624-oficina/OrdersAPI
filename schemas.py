from pydantic import BaseModel
from typing import Optional

class userSchema(BaseModel):
    name: str
    email: str
    password: str
    active: Optional[bool]
    admin: Optional[bool]

    # conectar este schema á base de dados
    class Config:
        from_attributes = True

class OderSchema(BaseModel):
    user_id: int

    class Config:
        from_attributes = True
