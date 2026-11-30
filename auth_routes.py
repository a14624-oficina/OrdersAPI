from fastapi import APIRouter
from models import User, db
from sqlalchemy.orm import sessionmaker  

auth_router = APIRouter(prefix="/auth",tags=["auth"])  

order_router = APIRouter(prefix="/orders",tags=["orders"])

@auth_router.get("/")#http://127.0.0.1.8000/auth/
async def index():
    return {"message":"You have acessed the auth routes"}, 200

@auth_router.post("/register")
async def register(name :str,email: str, password:str):
    #Abrir uma nova sessão 
    
    Session = sessionmaker()
    session = Session()

    #Saber se utilizar já  está registar 
    user = session.query(User).filter(User.email==email).first()

    if user:
        return{"message ":"An user with this email already exists"}
    else:
        new_user = User(name,email,password)
        session.add(new_user)
        session.commit()
        return{"message": "User registered with sucess"}


# Erros de segurança no codigo 
# Perâmetro da função um User e não "dados soltos"
# Falta o HTTP Code Status 
# Password não esta configurado 
# Não há fecho da sessão
# Não há garantia que o commit seja completamente  executado 

