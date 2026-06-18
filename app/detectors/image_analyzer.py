import io
from datetime import datetime
from typing import List, Dict
from PIL import Image
import pytesseract
import os

from .pattern_detector import PatternDetector
from .inappropriate_content_detector import InappropriateContentDetector
from app.models.responses import AnalysisResponse, SensitiveData, InappropriateContent


class ImageAnalyzer:
    """Classe principal que coordena a análise de imagens"""

    def __init__(self):
        self.pattern_detector = PatternDetector()
        self.content_detector = InappropriateContentDetector()

    def analyze(self, image_bytes: bytes, filename: str) -> AnalysisResponse:
        """
        Realiza análise completa da imagem.
        Retorna AnalysisResponse com todos os dados encontrados.
        """
        # Abrir imagem
        try:
            image = Image.open(io.BytesIO(image_bytes))
        except Exception as e:
            raise ValueError(f"Erro ao processar imagem: {str(e)}")

        # Extrair texto usando OCR
        ocr_text = self._extract_text_from_image(image)

        # Detectar dados sensíveis através de padrões
        sensitive_findings = self.pattern_detector.detect_sensitive_patterns(ocr_text)

        # Analisar conteúdo impróprio
        inappropriate_findings = self.content_detector.analyze(image)

        # Processar resultados
        sensitive_data_list = [
            SensitiveData(
                type=finding["type"],
                value=finding["value"],
                confidence=finding["confidence"],
                location="Detectado no texto extraído"
            )
            for finding in sensitive_findings
        ]

        inappropriate_content_list = [
            InappropriateContent(
                category=finding["category"],
                confidence=finding["confidence"],
                detected=finding["detected"]
            )
            for finding in inappropriate_findings
        ]

        # Calcular nível de risco
        has_sensitive = len(sensitive_data_list) > 0
        has_inappropriate = any(item.detected for item in inappropriate_content_list)

        risk_level = self._calculate_risk_level(
            has_sensitive,
            has_inappropriate,
            sensitive_data_list
        )

        # Gerar resumo
        summary = self._generate_summary(
            has_sensitive,
            has_inappropriate,
            sensitive_data_list,
            inappropriate_content_list
        )

        return AnalysisResponse(
            success=True,
            filename=filename,
            risk_level=risk_level,
            has_sensitive_data=has_sensitive,
            has_inappropriate_content=has_inappropriate,
            sensitive_data=sensitive_data_list,
            inappropriate_content=inappropriate_content_list,
            summary=summary,
            timestamp=datetime.utcnow().isoformat()
        )

    def _extract_text_from_image(self, image: Image.Image) -> str:
        """Extrai texto da imagem usando Tesseract OCR"""
        try:
            # Tesseract precisa estar instalado no sistema
            # Windows: https://github.com/UB-Mannheim/tesseract/wiki
            # Linux: sudo apt-get install tesseract-ocr
            # macOS: brew install tesseract
            text = pytesseract.image_to_string(image)
            return text
        except Exception as e:
            print(f"Erro ao extrair texto com Tesseract: {str(e)}")
            return ""

    def _calculate_risk_level(
        self,
        has_sensitive: bool,
        has_inappropriate: bool,
        sensitive_data: List[SensitiveData]
    ) -> str:
        """Calcula o nível de risco da imagem"""
        if not has_sensitive and not has_inappropriate:
            return "low"

        risk_score = 0

        if has_inappropriate:
            risk_score += 3

        if has_sensitive:
            # Dados críticos aumentam muito o risco
            critical_types = {"cpf", "cnpj", "credit_card"}
            high_confidence_critical = any(
                item.type in critical_types and item.confidence > 0.9
                for item in sensitive_data
            )

            if high_confidence_critical:
                risk_score += 3
            else:
                risk_score += 2

        if risk_score >= 3:
            return "high"
        elif risk_score >= 2:
            return "medium"
        else:
            return "low"

    def _generate_summary(
        self,
        has_sensitive: bool,
        has_inappropriate: bool,
        sensitive_data: List[SensitiveData],
        inappropriate_content: List[InappropriateContent]
    ) -> str:
        """Gera resumo textual da análise"""
        parts = []

        if has_sensitive:
            types_found = set(item.type for item in sensitive_data)
            parts.append(f"Detectados dados sensíveis: {', '.join(types_found)}")

        if has_inappropriate:
            inappropriate_types = [
                item.category for item in inappropriate_content
                if item.detected
            ]
            if inappropriate_types:
                parts.append(f"Conteúdo impróprio detectado: {', '.join(inappropriate_types)}")

        if not parts:
            return "Nenhum dado sensível ou conteúdo impróprio detectado. Risco baixo."

        return "; ".join(parts)
