from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username="postgres",
    password="xxxxxx",
    host="localhost",
    port=5432,
    database="blogdb",
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind= engine)

Base = declarative_base()