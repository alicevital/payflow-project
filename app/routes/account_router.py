from app.dtos.account_dto import AccountRequest, AccountResponse
from fastapi import APIRouter
import uuid

account_router = APIRouter(prefix="/account_router")

@account_router.get("/list/account") 
def list_account() -> AccountResponse:
    return AccountResponse(id="aq1234", description="Conta de Alice", value=123.50, type="Banco")


@account_router.post("/create/account", status_code=201)
def create_account(account: AccountRequest) -> AccountResponse:
    new_account = {
        "id": str(uuid.uuid4()),
        "description": account.description,
        "value": account.value,
        "type": account.type
    }
    return new_account