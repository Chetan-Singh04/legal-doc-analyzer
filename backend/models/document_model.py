from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class LegalDocument:
    """Schema for storing legal document analysis results."""
    
    filename: str
    text: str
    summary: str
    risks: str
    similarity_score: Optional[float] = None
    document_id: Optional[str] = None
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert document to dictionary for MongoDB storage."""
        return {
            "filename": self.filename,
            "text": self.text,
            "summary": self.summary,
            "risks": self.risks,
            "similarity_score": self.similarity_score,
            "created_at": self.created_at
        }
    
    @staticmethod
    def from_dict(data: dict) -> "LegalDocument":
        """Create document instance from dictionary."""
        return LegalDocument(
            filename=data.get("filename"),
            text=data.get("text"),
            summary=data.get("summary"),
            risks=data.get("risks"),
            similarity_score=data.get("similarity_score"),
            document_id=str(data.get("_id")) if "_id" in data else None,
            created_at=data.get("created_at")
        )
