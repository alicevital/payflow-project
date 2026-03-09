from typing import Optional
from pydantic import BaseModel

class AccountResponse(BaseModel):
    id: Optional[str]
    description: str
    value: float
    type: str

class AccountRequest(BaseModel):
    description: str
    value: float
    type: str
