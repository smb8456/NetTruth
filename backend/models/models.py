from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from db.database import Base
#--> Defines table from user submitted source (URL)
class Source(Base):
    __tablename__ = "source"
    
    source_id = Column(String, primary_key=True, index=True) 
    URL = Column(String, nullable=False)
    
    title = Column(String)
    author = Column(String)
    published_at = Column(String)
    description = Column(String)
    publisher = Column(String)
    content = Column(String)
    status = Column(String)
    session_id = Column(String, index=True)
    content_type = Column(String, default="webpage")
    created_at = Column(DateTime, server_default=func.now())
    
    analysis = relationship(argument="Analysis", back_populates="source")

class Analysis(Base):
    __tablename__ = "analysis"
    
    id = Column(Integer, primary_key=True, index=True) 
    source_id = Column(String, ForeignKey("source.source_id")) 
    sentiment = Column(String)
    report = Column(String)
    created_at = Column(DateTime, server_default=func.now())
    
    source = relationship(argument="Source", back_populates="analysis")