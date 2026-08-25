from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import models.users

DB_URL = "postgresql://learnFastAPI:AJPerry1@centos.dageco.in:5432/learnfastapi"

engine = create_engine(DB_URL)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

models.users.Base.metadata.create_all(bind=engine)

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()