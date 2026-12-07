from fastapi import APIRouter, Depends,HTTPException
from models import User, db
from sqlalchemy.orm import sessionmaker  
from depedencies import get_session
from main import CRYPT_CONTEXT 
from schemas import userSchema

auth_router = APIRouter(prefix="/auth",tags=["auth"])  

order_router = APIRouter(prefix="/orders",tags=["orders"])

@auth_router.get("/")#http://127.0.0.1.8000/auth/
async def index():
    return {"message":"You have acessed the auth routes"}, 200

@auth_router.post("/register")
async def register(u:userSchema,email: str, password:str, session = Depends(get_session)):



    #Saber se utilizar já  está registar 
    user = session.query(User).filter(User.email==u.email).first()

    if user:
        raise HTTPException(status_code=400,detail="An user with this email already exists")
    else:
        password_crypt = CRYPT_CONTEXT.hash(password)
        new_user = User(u.name,u.email,u.password_crypt,u.active if u.active is not None else True,u.admin if u.admin is not None else False )
        session.add(new_user)
        session.commit()
        return{"message": "User registered with sucess"},200



