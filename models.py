from sqlalchemy import Column, String
from database import Base
import uuid

class Messages(Base):
    __tablename__ = "messages"
    
    id = Column(String, primary_key= True, index= True, default= lambda: str(uuid.uuid4()))
    name = Column(String, index= True)
    email = Column(String, index= True, unique= True)
    message = Column(String)