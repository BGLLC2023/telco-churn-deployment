from models import Base 
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker




DATABASE_URL = "sqlite+aiosqlite:///./churn.db"

engine = create_async_engine(DATABASE_URL, echo=True)

async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

async def async_session():
    async with async_session_maker() as session:
        yield session

