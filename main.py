from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import models, schemas, repository
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@app.get("/notes", response_model=List[schemas.Note])
def read_notes(category_id: Optional[int] = None, db: Session = Depends(get_db)):
    return repository.get_notes(db, category_id)

@app.post("/notes", response_model=schemas.Note)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    return repository.create_note(db, note)

@app.put("/notes/{note_id}")
def update_note(note_id: int, note: schemas.NoteCreate, db: Session = Depends(get_db)):
    return repository.update_note(db, note_id, note)

@app.post("/notes/{note_id}/archive")
def archive_note(note_id: int, db: Session = Depends(get_db)):
    return repository.toggle_archive(db, note_id)

@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    repository.delete_note(db, note_id)
    return {"status": "ok"}

@app.get("/categories", response_model=List[schemas.Category])
def list_categories(db: Session = Depends(get_db)):
    return repository.get_categories(db)

@app.post("/categories", response_model=schemas.Category)
def add_category(cat: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return repository.create_category(db, cat)