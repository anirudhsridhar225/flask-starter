from pydantic import BaseModel


class UserBase(BaseModel):
    id: str


class User(UserBase):
    name: str

    model_config = {
        "from_attributes": True
    }
