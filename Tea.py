from pydantic import BaseModel

class Tea(BaseModel):
	id: int
	name: str
	origin: str
