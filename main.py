from fastapi import FastAPI, HTTPException, Depends
from schemas import BookmarkCreate, BookmarkOut
from models import SessionLocal, Bookmark
from typing import Optional, List


app = FastAPI(title = "Bookmark Manager API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@app.post("/bookmarks", response_model=BookmarkOut)

def create_bookmark(bm: BookmarkCreate, db = Depends(get_db)):
    new_bookmark = Bookmark(title=bm.title, url=bm.url, tags=bm.tags)
    db.add(new_bookmark)
    db.commit()
    db.refresh(new_bookmark)
    return new_bookmark

@app.get("/bookmarks", response_model = List[BookmarkOut])

def list_bookmarks(tag: Optional[str] = None, q: Optional[str] = None, db = Depends(get_db)):
    query = db.query(Bookmark)
    if tag:
        query = query.filter(Bookmark.tags.contains(tag))
    if q:
        query = query.filter(Bookmark.title.contains(q))
    results = query.all()
    return results

@app.delete("/bookmarks/{bookmark_id}")
def delete_bookmark(bookmark_id: int, db = Depends(get_db)):
    obj =db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()
    if obj:
        db.delete(obj)
        db.commit()
        return {"deleted": bookmark_id}
    else:
        raise HTTPException(status_code=404, detail="No Bookmark")
    
    
    
