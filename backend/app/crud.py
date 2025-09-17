from sqlalchemy.orm import Session
from . import models

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, username: str, hashed_password: str, role: str = 'patient'):
    user = models.User(username=username, hashed_password=hashed_password, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def create_record(db: Session, owner_id: int, title: str, content: str, filename: str | None):
    rec = models.Record(owner_id=owner_id, title=title, content=content, filename=filename)
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec

def get_records_for_user(db: Session, user_id: int):
    return db.query(models.Record).filter(models.Record.owner_id == user_id).all()

def get_record(db: Session, record_id: int):
    return db.query(models.Record).filter(models.Record.id == record_id).first()
