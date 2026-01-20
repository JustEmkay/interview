from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


URL = "sqlite:///./data.db"

engine = create_engine(url= URL)
SessionLocal = sessionmaker(bind= engine)
Base = declarative_base()