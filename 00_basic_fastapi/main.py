from fastapi import FastAPI
from src.todo.router import todoRoute
from src.auth.router import authRoute
from src.utils.settings import settings
from src.utils.database import Base, engine
from contextlib import asynccontextmanager

# @asynccontextmanager
# async def onStart(app):
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)

#     yield
#     await engine.dispose()
#     print("DB connection done")


# app = FastAPI(lifespan=onStart)

app = FastAPI()

app.include_router(todoRoute,prefix="/v1")
app.include_router(authRoute,prefix="/v1")