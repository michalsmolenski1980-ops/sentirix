from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# Ten schemat określa, jakie dane są potrzebne do STWORZENIA kontaktu.
# Nie ma tu 'id' ani 'created_at', bo są one generowane automatycznie przez bazę danych.
class ContactCreate(BaseModel):
    phone_number: Optional[str] = None
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None

# Ten schemat określa, jakie dane będziemy ZWRACAĆ, gdy ktoś poprosi o dane kontaktu.
# Zawiera już 'id' i 'created_at'.
class Contact(BaseModel):
    id: int
    phone_number: Optional[str] = None
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    created_at: datetime

    # Ta konfiguracja mówi Pydantic, że model ma być kompatybilny z ORM (SQLAlchemy).
class Config:
    from_attributes = True