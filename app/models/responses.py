from pydantic import BaseModel
from typing import List, Dict, Optional


class SensitiveData(BaseModel):
    type: str  # "cpf", "cnpj", "rg", "credit_card", "email", "phone"
    value: str
    confidence: float  # 0-1
    location: Optional[str] = None  # Descrição da localização na imagem


class InappropriateContent(BaseModel):
    category: str  # "violence", "blood", "adult", "explicit"
    confidence: float  # 0-1
    detected: bool


class AnalysisResponse(BaseModel):
    success: bool
    filename: str
    risk_level: str  # "low", "medium", "high"
    has_sensitive_data: bool
    has_inappropriate_content: bool

    sensitive_data: List[SensitiveData]
    inappropriate_content: List[InappropriateContent]

    summary: str
    timestamp: str

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "filename": "document.jpg",
                "risk_level": "high",
                "has_sensitive_data": True,
                "has_inappropriate_content": False,
                "sensitive_data": [
                    {
                        "type": "cpf",
                        "value": "123.456.789-00",
                        "confidence": 0.95,
                        "location": "canto superior esquerdo"
                    }
                ],
                "inappropriate_content": [],
                "summary": "Imagem contém CPF visível - Alto risco",
                "timestamp": "2024-01-01T12:00:00"
            }
        }
