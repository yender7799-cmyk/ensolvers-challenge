from pydantic import BaseModel
from typing import Optional, List

class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int
    class Config:
        from_attributes = True

class NoteBase(BaseModel):
    content: str
    category_id: Optional[int] = None

class NoteCreate(NoteBase):
    pass

class Note(NoteBase):
    id: int
    content: str
    archived: bool
    category: Optional[Category] = None  # Esto es lo que faltaba para ver el nombre de la categoría
    class Config:
        from_attributes = True