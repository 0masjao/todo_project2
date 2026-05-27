import psycopg2
import os
import time

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


def get_connection():
    while True:
        try:
            conn = psycopg2.connect(
                dbname="postgres",
                user="postgres",
                password="Marusik.123",
                host=os.getenv("DB_HOST", "localhost")
            )
            return conn
        except psycopg2.OperationalError:
            print("Ждём базу данных...")
            time.sleep(2)


DATABASE_URL = "postgresql+psycopg2://postgres:Marusik.123@localhost:5432/postgres"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


def create_tables():
    Base.metadata.create_all(bind=engine)