from typing import List, Optional, Dict
from datetime import datetime
from pydantic import BaseModel, HttpUrl
from uuid import UUID

#--> Defines the strucutre of the data coming in so pydantic can validate it.
class SourceCreate(BaseModel):
    URL: HttpUrl
    
class SourceResponse(BaseModel):
    source_id: UUID
    session_id: str
    URL: str
    title: Optional[str]
    publisher: Optional[str]
    author: Optional[str]
    published_at: Optional[datetime]
    created_at: Optional[datetime]

    #--> Specify the attribute we want to have
    """class Config:
        orm_mode = True"""
    
class AnalysisCreate(BaseModel):
    sentiment: str
    sentiment_score: float
    credibility_score: float
    keywords: List[str]
    summary: Optional[str]

class AnalysisResponse(BaseModel):
    id: UUID
    source_id: UUID

    #--> Specify the attribute we want to have
    class Config:
        from_attributes = True