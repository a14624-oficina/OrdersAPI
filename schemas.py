from pydantic import BaseModel
from typing import Optional

class userSchema(BaseModel):
    nome: str
    email: str
    password: str
    active: Optional[bool]
    admin: Optional[bool]

    # conectar este schema á base de dados
    class Config:
        from_attributes = True