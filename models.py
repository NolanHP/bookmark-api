from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///./bookmarks.db")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Bookmark(Base):
    __tablename__ = "bookmarks"
    
    id = Column(Integer, primary_key = True, index = True)
    title = Column(String, nullable = False)
    url = Column(String, nullable = False)
    tags = Column(String, default="")
    
Base.metadata.create_all(bind=engine)