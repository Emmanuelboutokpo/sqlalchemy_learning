from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("URL")

# Moteur de base de données (async)
engine = create_async_engine(DATABASE_URL, echo=True)

# Factory pour créer des sessions
async_session = async_sessionmaker(engine, expire_on_commit=False)

# Base pour les modèles
class Base(DeclarativeBase):
    pass

# Dépendance pour FastAPI
async def get_db():
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()