from sqlalchemy.orm import Session
from . import models, schemas

# To jest nasza pierwsza funkcja CRUD - do tworzenia (Create).
def create_contact(db: Session, contact: schemas.ContactCreate):
    """
    Funkcja, która przyjmuje sesję do bazy danych (db) i dane nowego kontaktu (contact),
    a następnie tworzy nowy rekord w bazie i go zwraca.
    """
    # Tworzymy obiekt modelu SQLAlchemy na podstawie danych z naszego schematu
    db_contact = models.Contact(
        phone_number=contact.phone_number,
        email=contact.email,
        first_name=contact.first_name,
        last_name=contact.last_name
    )
    # Dodajemy nowy obiekt do sesji
    db.add(db_contact)
    # Zatwierdzamy zmiany w bazie danych (zapisujemy rekord)
    db.commit()
    # Odświeżamy nasz obiekt, aby zawierał dane wygenerowane przez bazę (np. id)
    db.refresh(db_contact)
    # Zwracamy nowo utworzony kontakt
    return db_contact

def get_contacts(db: Session, skip: int = 0, limit: int = 100):
    """
    Funkcja, która pobiera listę kontaktów z bazy danych.
    - 'skip': ile rekordów pominąć (dla paginacji).
    - 'limit': maksymalna liczba rekordów do zwrócenia.
    """
    return db.query(models.Contact).offset(skip).limit(limit).all()