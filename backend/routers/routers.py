import uuid
from typing import Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Cookie, Response, BackgroundTasks
from sqlalchemy.orm import Session
from db.database import get_db, SessionLocal, create_tables
from models.models import Source, Analysis
from schemas.schemas import SourceCreate, SourceResponse, AnalysisCreate, AnalysisResponse
from core.Scan import Scan

router = APIRouter(
    prefix="/source",
    tags=["source"]
)

create_tables()

def get_session_id(session_id: Optional[str] = Cookie(None)):
    if not session_id:
        session_id = str(uuid.uuid4())
    return session_id

@router.post("/upload", response_model=SourceResponse)
def upload_source(
    request: SourceCreate, 
    background_tasks: BackgroundTasks,
    response: Response,
    session_id: str = Depends(get_session_id), 
    db: Session = Depends(get_db)
):
    print("Accessing upload endpoint")
    
    response.set_cookie(key="session_id", value=session_id, httponly=True)
    
    #--> Generates unique source ID using UUID
    source_id = str(uuid.uuid4())
    
    string_url = str(request.URL)
    
    #--> Creates database Source object (Table)
    scan = Source(
        source_id = source_id,
        session_id = session_id,
        URL = string_url,
        status = "pending"
    )
    
    db.add(scan)
    db.commit()
    db.refresh(scan)
    
    #--> Background task, scan the URL (Source)
    print("Scheduling background task")
    background_tasks.add_task(scan_task, source_id=source_id, url=str(string_url), session_id=session_id)
    
    return scan

def scan_task(source_id: str, url: str, session_id: str):
    print("Doing  background task")
    db = SessionLocal()
    
    try:
        print("In try block")
        scan = db.query(Source).filter(Source.source_id == source_id).first()
        
        if not scan:
            print("Scan object not found!")
            return
        
        #--> Create Scan() class instance to scrape metadata
        scanner = Scan(url)
        #--> Update Source object 
        print("Updating source object")
        scan.title = scanner.get_title()
        scan.author = scanner.get_author()
        scan.publisher = scanner.get_publisher()
        scan.description = scanner.get_description()
        scan.content = scanner.get_content()
        scan.published_at = scanner.get_date_published()
        
        #--> Commit changes to database
        db.commit()
        db.refresh(scan)
    except Exception as e:
        print(f"The Error is: {e}")
    finally:
        db.close()

@router.get("/{source_id}/about", response_model=SourceResponse)
def get_about_source(source_id: str, db: Session = Depends(get_db)):
    scan = db.query(Source).filter(Source.source_id == source_id).first()
    
    if not scan:
        raise HTTPException(status_code=404, detail="Source not found")
    
    return scan
    
    