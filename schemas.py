from pydantic import BaseModel, Field

class OrderRequest(BaseModel):
    order_id: str = Field(
        min_length=1, description= "The order ID to look up"
    )