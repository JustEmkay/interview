from pydantic import EmailStr, BaseModel


class MessageBase(BaseModel):
    
    name: str
    email: EmailStr
    message: str 

class MessageCreate(MessageBase):
    pass
    
class MessageResponse(MessageBase):
    id: str
    
    class Config:
        from_attributes = True