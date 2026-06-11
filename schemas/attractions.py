from pydantic import BaseModel

class Attractions(BaseModel):
    attractions: list[str]