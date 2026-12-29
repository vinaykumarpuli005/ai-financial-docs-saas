"""Database models for the Financial Document SaaS."""

from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Document(Base):
    """SQLAlchemy model for stored documents."""

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String(36), unique=True, index=True, nullable=False)
    filename = Column(String(255), nullable=False)
    storage_path = Column(String(500), nullable=False)
    status = Column(
        String(50), default="pending"
    )  # pending, processing, processed, failed
    extracted_data = Column(Text, nullable=True)  # JSON string
    processing_time = Column(Float, nullable=True)
    word_count = Column(Integer, nullable=True, default=0)
    created_at = Column(
        DateTime, nullable=False, default=__import__("datetime").datetime.utcnow
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        default=__import__("datetime").datetime.utcnow,
        onupdate=__import__("datetime").datetime.utcnow,
    )

    # Property to easily get parsed extracted_data
    @property
    def extracted_data_dict(self) -> dict:
        """Return extracted_data as a Python dict."""
        import json

        if self.extracted_data:
            return json.loads(self.extracted_data)
        return {}


class User(Base):
    """User account model (auth ready)."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(
        DateTime, nullable=False, default=__import__("datetime").datetime.utcnow
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        default=__import__("datetime").datetime.utcnow,
        onupdate=__import__("datetime").datetime.utcnow,
    )
