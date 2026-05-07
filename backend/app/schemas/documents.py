from pydantic import BaseModel


class CollectionCreate(BaseModel):
    name: str
    description: str | None = None


class DocumentCreateResponse(BaseModel):
    id: int
    filename: str
    status: str
