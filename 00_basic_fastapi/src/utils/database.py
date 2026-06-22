from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine, AsyncAttrs
from sqlalchemy.orm import DeclarativeBase
from src.utils.settings import settings

engine = create_async_engine(url=settings.DATABASE_URL,echo=settings.DEBUG)

AsyncLocalSession = async_sessionmaker(
    bind=engine
)

class Base(AsyncAttrs,DeclarativeBase):
    pass

# async def get_db():
#     async with AsyncLocalSession() as session:
#         yield session


async def get_db():
    session = AsyncLocalSession()
    try:
        yield session
    finally:
        await session.close()

