from sqlalchemy import Column, Integer, String, func, DateTime
from src.core.database import Base
from sqlalchemy.orm import relationship

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    birth_year = Column(Integer, nullable=False)
    country = Column(String, nullable=False)
    memories = relationship("Memory", back_populates="patient", cascade="all, delete-orphan")
    created_at = Column(DateTime(timezone=True), server_default=func.now())