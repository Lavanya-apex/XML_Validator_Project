from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base


class Validation(Base):
    """Validation model"""
    __tablename__ = "validations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    validation_type = Column(String(50), nullable=False)  # 'file', 'url', 'batch'
    source = Column(String(1000), nullable=False)  # filename or URL
    status = Column(String(50), nullable=False, index=True)  # 'success', 'failed', 'partial'
    results = Column(JSON, nullable=False)  # validation results
    error_details = Column(JSON)  # error information
    execution_time = Column(Float)  # seconds
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # Relationships
    user = relationship("User", back_populates="validations")

