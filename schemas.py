from pydantic import BaseModel


class BookmarkCreate(BaseModel):
    title: str
    url: str
    tags: str = ""
    
class BookmarkOut(BookmarkCreate):
    id: int
    class Config:
        from_attributes = True
    