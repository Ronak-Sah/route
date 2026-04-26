from pydantic import BaseModel,Field,EmailStr

class User(BaseModel):
    username:str
    password:str
    email:str
    role:str
    address:str

    class Config:
        from_attributes = True
    
class Token(BaseModel):
    access_token:str
    token_type:str

    class Config:
        from_attributes = True

class CreateConsignment(BaseModel):
    consignment_name:str
    tracker:str
    dispatched_from:str
    destination:str

    class Config:
        from_attributes = True
    
class GetConsignment(BaseModel):
    consignment_name:str
    tracker:list
    dispatched_from:str
    destination:str
    image:str
    qr_code:str

    class Config:
        from_attributes=True

class Consignment(BaseModel):
    consignment_name:str
    tracker:list
    dispatched_from:str
    destination:str
    image:str
    qr_code:str

    class Config:
        from_attributes=True

class UpdateConsignment(BaseModel):
    consignment_name:str = Field(default=None) 
    dispatched_from:str = Field(default=None)
    destination:str = Field(default=None)

    class Config:
        from_attributes=True

class Profile(BaseModel):
    firstname:str = Field(default=None)
    lastname:str = Field(default=None)
    address:str = Field(default=None)

    class Config:
        from_attributes=True