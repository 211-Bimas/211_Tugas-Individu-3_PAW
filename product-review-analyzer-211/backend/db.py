from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy.ext.declarative import declarative_base

DB_URL = "postgresql://postgres:abims@localhost:5432/tugas3_211_db"

engine = create_engine(DB_URL)
DBSession = scoped_session(sessionmaker(bind=engine))
Base = declarative_base()

def get_db_session(request):
    return DBSession()