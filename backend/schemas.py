from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class Login(BaseModel):
    email: str
    password: str


class Transfer(BaseModel):
    from_account: int
    to_account: int
    amount: float


class ServiceRequestCreate(BaseModel):
    customer_id: int
    type: str
    description: str


class StaffCreate(BaseModel):
    name: str
    role: str
    email: str
    password: str