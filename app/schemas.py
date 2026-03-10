from pydantic import BaseModel


class ProductSchema(BaseModel):

    name: str
    category: str
    price: int | float
