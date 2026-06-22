from fastapi import HTTPException, status, Request
from sqlalchemy import select
from src.auth.models import User
from sqlalchemy.ext.asyncio import AsyncSession
from src.auth.schemas import Register, Login
from src.utils.settings import settings
from datetime import timedelta, datetime

from pwdlib import PasswordHash
import jwt

pwd = PasswordHash.recommended()

def get_hashed_password(password:str) -> str:
    return pwd.hash(password)

def verify_password(password:str,hash_password:str) -> bool:
    return pwd.verify(password,hash_password)

async def RegisterController(user:Register,db:AsyncSession):
    isUser = await db.execute(select(User).where(User.username == user.username))
    if isUser.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Username already exists...")
    
    newUser = User(
        name = user.name,
        username = user.username,
        hashed_password = get_hashed_password(user.password)
    )

    db.add(newUser)
    await db.commit()
    await db.refresh(newUser)
    return newUser
    
    
async def LoginController(user:Login,db:AsyncSession):
    isUser = await db.execute(select(User).where(User.username == user.username))
    isUser = isUser.scalar_one_or_none()
    if not isUser:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You entered wrong username")
    
    if not verify_password(user.password,isUser.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You entered wrong password")
    
    exp_time = datetime.now() + timedelta(minutes=30)
    token = jwt.encode({"_id":isUser.id,"exp":exp_time},settings.SECRET_KEY,"HS256")
    return {"token":token}


async def IsAuthController(request:Request,db:AsyncSession):
    token = request.headers.get("Authorization","")
    token = token.split(" ")[-1]
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail={"error":"You are Unauthorized!"})
    
    try:
        data = jwt.decode(token,settings.SECRET_KEY,"HS256")
    except:
        data = {}
    
    user_id = data.get("_id")
    time = data.get("exp")

    if time < datetime.now():
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail={"error":"Token Expired"})

    user = await db.execute(select(User).where(User.id == user_id))
    user = user.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail={"error":"You are Unauthorized!"})

    return user