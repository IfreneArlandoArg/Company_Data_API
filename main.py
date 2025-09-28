from typing import Union

from fastapi import FastAPI
from src_routes.endpoints import router

app = FastAPI()
app.include_router(router)
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}