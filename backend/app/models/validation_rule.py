from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base


class ValidationRule(Base):
    """Validation rule model"""
    __tablename__ = "validation_rules"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    required_elements = Column(JSON)  # ["Name", "Age", "Email"]
    element_types = Column(JSON)  # {"Age": "int", "Height": "float"}
    custom_rules = Column(JSON)  # Future: XPath validation rules
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="validation_rules")

