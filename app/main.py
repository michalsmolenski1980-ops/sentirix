from typing import List # <--- DODAJ TEN IMPORT NA GÓRZE PLIKU
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import crud, models, schemas
from .database import SessionLocal, engine

# Ta linia wciąż jest ważna - tworzy tabele przy starcie
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sentirix Core API")

# === Funkcja pomocnicza (Dependency) do zarządzania sesją bazy danych ===
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
# =======================================================================


# Endpoint do tworzenia nowego kontaktu
@app.post("/contacts/", response_model=schemas.Contact)
def create_new_contact(contact: schemas.ContactCreate, db: Session = Depends(get_db)):
    """
    Tworzy nowy kontakt w bazie danych.
    - 'contact: schemas.ContactCreate': Oczekuje danych zgodnych z naszym schematem tworzenia.
    - 'db: Session = Depends(get_db)': Magia FastAPI. Automatycznie tworzy sesję
      do bazy danych dla tego zapytania i zamyka ją po zakończeniu.
    """
    return crud.create_contact(db=db, contact=contact)

# Endpoint do odczytywania listy kontaktów
@app.get("/contacts/", response_model=List[schemas.Contact])
def read_contacts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Pobiera listę wszystkich kontaktów z bazy danych.
    """
    contacts = crud.get_contacts(db, skip=skip, limit=limit)
    return contacts

@app.get("/")
def read_root():
    return {"message": "Witaj w Sentirix API."}