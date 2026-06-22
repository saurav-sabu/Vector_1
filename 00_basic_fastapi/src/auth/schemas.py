from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from fastapi import HTTPException

class Register(BaseModel):
    name: str
    username: str
    password: str = Field(min_length=8)
    rePassword: str = Field(min_length=8)

    @model_validator(mode="after")
    def pass_check(self):
        if self.password != self.rePassword:
            raise HTTPException(status_code=400,detail="Password Do not match")

        return self

class Login(BaseModel):
    username: str
    password: str = Field(min_length=8)


class UserResponse(BaseModel):
    name: str
    username: str
    created_at: datetime
    last_login: datetime
    is_active: bool
    