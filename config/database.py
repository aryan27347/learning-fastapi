from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import models.users
from dotenv import load_dotenv
import os

load_dotenv()


DB_URL = os.getenv("DB_URL")

engine = create_engine(DB_URL)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

models.users.Base.metadata.create_all(bind=engine)

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()