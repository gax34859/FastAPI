from sqlalchemy import Boolean, Column, Integer, String
from database import Base

class Miasto(Base):
    __tablename__ = "miasta"

    id_miasta = Column(Integer, primary_key=True, index=True)
    nazwa_miasta = Column(String(25), unique=True)


class Pytanie(Base):
    __tablename__ = "pytania"

    id_pytania = Column(Integer, primary_key=True, index=True)
    tresc_pytania = Column(String(50), unique=True)
    odpowiedzi = Column(String(25),)
    poprawna_odpowiedz = Column(String(25),)