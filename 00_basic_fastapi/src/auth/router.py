from fastapi import APIRouter, Depends, Request
from src.auth.schemas import Register, Login, UserResponse
from sqlalchemy.ext.asyncio import AsyncSession
from src.utils.database import get_db
from src.auth.controller import RegisterController, LoginController, IsAuthController

authRoute = APIRouter(prefix="/auth")


@authRoute.post("/signup",response_model=UserResponse)
async def Register(user:Register,db:AsyncSession = Depends(get_db)):
    return await RegisterController(user,db)

@authRoute.post("/login")
async def Login(user:Login,db:AsyncSession = Depends(get_db)):
    return await LoginController(user,db)

@authRoute.get("/user",response_model=UserResponse)
async def UserDetails(request: Request,db:AsyncSession = Depends(get_db)):
    return await IsAuthController(request,db)