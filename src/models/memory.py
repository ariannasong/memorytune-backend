from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from src.core.database import Base


class Memory(Base):
    __tablename__ = "memories"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id", ondelete="CASCADE"), nullable=False)
    content = Column(String, nullable=False)
    year = Column(Integer, nullable=True)
    patient = relationship("Patient", back_populates="memories")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)