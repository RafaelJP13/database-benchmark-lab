from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, BigInteger, String, Integer, TIMESTAMP, text


class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = "customers"

    id = Column(BigInteger, primary_key=True, index=True)
    name = Column(String(150))
    email = Column(String(150))
    age = Column(Integer)
    city = Column(String(100))
    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )