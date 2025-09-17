from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from . import database, models, schemas, crud, auth, utils
from fastapi.security import OAuth2PasswordRequestForm
from starlette.responses import FileResponse
import shutil, os

app = FastAPI(title='Health Records System')
models.Base.metadata.create_all(bind=database.engine)

@app.post('/register', response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(database.SessionLocal)):
    if crud.get_user_by_username(db, user.username):
        raise HTTPException(status_code=400, detail='Username exists')
    hashed = auth.get_password_hash(user.password)
    u = crud.create_user(db, user.username, hashed, user.role)
    return u

@app.post('/token', response_model=schemas.Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.SessionLocal)):
    user = crud.get_user_by_username(db, form_data.username)
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail='Incorrect username or password')
    access_token = auth.create_access_token(data={'sub': user.username})
    return {'access_token': access_token, 'token_type': 'bearer'}

@app.post('/records', response_model=schemas.RecordOut)
def create_record(record: schemas.RecordCreate, db: Session = Depends(database.SessionLocal), current_user: models.User = Depends(auth.get_current_user)):
    rec = crud.create_record(db, owner_id=current_user.id, title=record.title, content=record.content, filename=None)
    return rec

@app.post('/records/upload', response_model=schemas.RecordOut)
def upload_record(title: str, file: UploadFile = File(...), db: Session = Depends(database.SessionLocal), current_user: models.User = Depends(auth.get_current_user)):
    filepath = os.path.join(utils.UPLOAD_DIR, file.filename)
    with open(filepath, 'wb') as buffer:
        shutil.copyfileobj(file.file, buffer)
    rec = crud.create_record(db, owner_id=current_user.id, title=title, content='[file]', filename=file.filename)
    return rec

@app.get('/records', response_model=list[schemas.RecordOut])
def list_records(db: Session = Depends(database.SessionLocal), current_user: models.User = Depends(auth.get_current_user)):
    if current_user.role == 'provider':
        return db.query(models.Record).all()
    return crud.get_records_for_user(db, current_user.id)

@app.get('/records/{record_id}/download')
def download_record(record_id: int, db: Session = Depends(database.SessionLocal), current_user: models.User = Depends(auth.get_current_user)):
    rec = crud.get_record(db, record_id)
    if not rec:
        raise HTTPException(status_code=404, detail='Record not found')
    if current_user.role != 'provider' and rec.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail='Not allowed')
    if not rec.filename:
        raise HTTPException(status_code=404, detail='No file attached')
    filepath = os.path.join(utils.UPLOAD_DIR, rec.filename)
    return FileResponse(filepath, filename=rec.filename)
