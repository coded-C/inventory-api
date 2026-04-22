from pydantic import BaseModel, ConfigDict


class ProductCreate(BaseModel):
    name: str
    quantity: int
    price: float


class TransctionCreate(BaseModel):
    product_id: int
    quantity: int


class ProductResponse(BaseModel):
    id: int
    name: str
    quantity: int
    price: float

    model_config = ConfigDict(from_attributes=True)


class TransactionResponse(BaseModel):
    id: int
    product_id: int
    quantity_change: int
    type: str

    model_config = ConfigDict(from_attributes=True)
