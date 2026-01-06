from typing import Any
from sqlalchemy.ext.declarative import declared_attr, declarative_base
from sqlalchemy.orm import DeclarativeMeta


class CustomBase:
    """Base class for all models"""
    
    # Generate __tablename__ automatically
    @declared_attr
    def __tablename__(cls) -> str:
        return cls.__name__.lower()


Base: DeclarativeMeta = declarative_base(cls=CustomBase)

