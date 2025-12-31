from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
from typing import Annotated
import models
from database import engine, SessionLocal
from sqlalchemy.orm import Session

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

class MiastoBase(BaseModel):
    id_miasta: int
    nazwa_miasta: str

class PytanieBase(BaseModel):
    id_pytania: int
    tresc_pytania: str
    odpowiedzi: str
    poprawna_odpowiedz: str



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]

@app.post("/miasta/", status_code=status.HTTP_201_CREATED)
async def dodaj_miasto(miasto: MiastoBase, db: db_dependency):
    db_miasto = models.Miasto(**miasto.model_dump())
    db.add(db_miasto)
    db.commit()

@app.get("/miasta/{id_miasta}", status_code=status.HTTP_200_OK)
async def znajdz_miasto(id_miasta: int, db: db_dependency):
    miasto = db.query(models.Miasto).filter(models.Miasto.id_miasta == id_miasta).first()
    if miasto is None:
        raise HTTPException(status_code=404, detail="Nie znaleziono miasta")
    return miasto