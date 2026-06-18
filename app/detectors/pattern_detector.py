import re
from typing import List, Dict, Tuple


class PatternDetector:
    """Detecta padrões de dados sensíveis usando expressões regulares"""

    # Padrões de CPF (formato: 123.456.789-00 ou 12345678900)
    CPF_PATTERN = re.compile(
        r'\b(\d{3}\.?\d{3}\.?\d{3}-?\d{2})\b'
    )

    # Padrões de CNPJ (formato: 12.345.678/0001-00 ou 12345678000100)
    CNPJ_PATTERN = re.compile(
        r'\b(\d{2}\.?\d{3}\.?\d{3}/?0001-?\d{2})\b'
    )

    # Padrões de RG (varia, formato simplificado)
    RG_PATTERN = re.compile(
        r'\b(\d{1,2}\.?\d{3}\.?\d{3}-?\d{1,2})\b'
    )

    # Padrões de cartão de crédito (16 dígitos, formato: 1234 5678 9012 3456)
    CREDIT_CARD_PATTERN = re.compile(
        r'\b(\d{4}[\s\-]?\d{4}[\s\-]?\d{4}[\s\-]?\d{4})\b'
    )

    # Email
    EMAIL_PATTERN = re.compile(
        r'\b([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})\b'
    )

    # Telefone brasileiro
    PHONE_PATTERN = re.compile(
        r'\b(\(?[1-9]{2}\)?[\s\-]?9?[\s\-]?\d{4}[\s\-]?\d{4})\b'
    )

    @staticmethod
    def is_valid_cpf(cpf_str: str) -> bool:
        """Valida um CPF usando o algoritmo de dígito verificador"""
        # Remove caracteres não numéricos
        cpf = re.sub(r'\D', '', cpf_str)

        if len(cpf) != 11 or len(set(cpf)) == 1:
            return False

        # Calcula primeiro dígito verificador
        sum1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
        digit1 = 11 - (sum1 % 11)
        digit1 = 0 if digit1 > 9 else digit1

        # Calcula segundo dígito verificador
        sum2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
        digit2 = 11 - (sum2 % 11)
        digit2 = 0 if digit2 > 9 else digit2

        return cpf[9] == str(digit1) and cpf[10] == str(digit2)

    @staticmethod
    def is_valid_cnpj(cnpj_str: str) -> bool:
        """Valida um CNPJ usando o algoritmo de dígito verificador"""
        cnpj = re.sub(r'\D', '', cnpj_str)

        if len(cnpj) != 14 or len(set(cnpj)) == 1:
            return False

        # Calcula primeiro dígito
        sum1 = sum(int(cnpj[i]) * (6 - i % 6) for i in range(8))
        sum1 += sum(int(cnpj[8 + i]) * (6 - i % 6) for i in range(2))
        digit1 = 11 - (sum1 % 11)
        digit1 = 0 if digit1 > 9 else digit1

        return cnpj[12] == str(digit1)

    def detect_sensitive_patterns(self, text: str) -> List[Dict]:
        """
        Detecta padrões de dados sensíveis no texto.
        Retorna lista de dicts com tipo, valor e confiança.
        """
        findings = []

        # Detectar CPF
        for match in self.CPF_PATTERN.finditer(text):
            cpf_value = match.group(1)
            if self.is_valid_cpf(cpf_value):
                findings.append({
                    "type": "cpf",
                    "value": cpf_value,
                    "confidence": 0.95,
                    "start": match.start(),
                    "end": match.end()
                })

        # Detectar CNPJ
        for match in self.CNPJ_PATTERN.finditer(text):
            cnpj_value = match.group(1)
            if self.is_valid_cnpj(cnpj_value):
                findings.append({
                    "type": "cnpj",
                    "value": cnpj_value,
                    "confidence": 0.95,
                    "start": match.start(),
                    "end": match.end()
                })

        # Detectar RG (com confiança menor pois é menos específico)
        for match in self.RG_PATTERN.finditer(text):
            findings.append({
                "type": "rg",
                "value": match.group(1),
                "confidence": 0.70,
                "start": match.start(),
                "end": match.end()
            })

        # Detectar cartão de crédito (mascara os primeiros dígitos)
        for match in self.CREDIT_CARD_PATTERN.finditer(text):
            card_value = match.group(1)
            # Valida formato básico (16 dígitos)
            if len(re.sub(r'\D', '', card_value)) >= 13:
                findings.append({
                    "type": "credit_card",
                    "value": card_value,
                    "confidence": 0.90,
                    "start": match.start(),
                    "end": match.end()
                })

        # Detectar emails
        for match in self.EMAIL_PATTERN.finditer(text):
            findings.append({
                "type": "email",
                "value": match.group(1),
                "confidence": 0.98,
                "start": match.start(),
                "end": match.end()
            })

        # Detectar telefones
        for match in self.PHONE_PATTERN.finditer(text):
            findings.append({
                "type": "phone",
                "value": match.group(1),
                "confidence": 0.85,
                "start": match.start(),
                "end": match.end()
            })

        return findings
