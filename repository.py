from sqlalchemy.orm import Session
import models, schemas

# NOTAS
def get_notes(db: Session, category_id: int = None):
    query = db.query(models.NoteModel)
    if category_id:
        query = query.filter(models.NoteModel.category_id == category_id)
    return query.all()

def create_note(db: Session, note: schemas.NoteCreate):
    db_note = models.NoteModel(content=note.content, category_id=note.category_id)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

def update_note(db: Session, note_id: int, note_data: schemas.NoteCreate):
    db_note = db.query(models.NoteModel).filter(models.NoteModel.id == note_id).first()
    if db_note:
        db_note.content = note_data.content
        if note_data.category_id is not None:
            db_note.category_id = note_data.category_id
        db.commit()
    return db_note

def toggle_archive(db: Session, note_id: int):
    db_note = db.query(models.NoteModel).filter(models.NoteModel.id == note_id).first()
    if db_note:
        db_note.archived = not db_note.archived
        db.commit()
    return db_note

def delete_note(db: Session, note_id: int):
    db_note = db.query(models.NoteModel).filter(models.NoteModel.id == note_id).first()
    if db_note:
        db.delete(db_note)
        db.commit()
        return True
    return False

# CATEGORIAS
def get_categories(db: Session):
    return db.query(models.CategoryModel).all()

def create_category(db: Session, cat: schemas.CategoryCreate):
    db_cat = models.CategoryModel(name=cat.name)
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat