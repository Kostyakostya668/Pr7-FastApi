from pydantic import BaseModel

class RoleBase(BaseModel):
    name: str

class RoleCreate(RoleBase):
    pass

class Role(RoleBase):
    id: int

    model_config = {"from_attributes": True}


class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    role_name: str  


class User(UserBase):
    id: int
    role_id: int

    model_config = {"from_attributes": True}