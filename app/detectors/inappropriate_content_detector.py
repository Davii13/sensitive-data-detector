import os
from typing import List, Dict
from PIL import Image
import io

try:
    from google.cloud import vision
    # Desativar Google Vision (requer billing no Google Cloud)
    GOOGLE_VISION_AVAILABLE = False
except ImportError:
    GOOGLE_VISION_AVAILABLE = False


class InappropriateContentDetector:
    """Detecta conteúdo impróprio usando Google Vision API"""

    # Categorias de conteúdo que indicam dados sensíveis ou impróprios
    SENSITIVE_CONTENT_CATEGORIES = {
        "VIOLENCE": "violence",
        "BLOOD": "blood",
        "ADULT": "adult",
        "EXPLICIT": "explicit",
    }

    def __init__(self):
        self.client = None
        self.use_google_vision = GOOGLE_VISION_AVAILABLE and self._init_google_vision()

    def _init_google_vision(self) -> bool:
        """Inicializa cliente do Google Vision API"""
        try:
            # Tenta variável de ambiente primeiro
            credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

            # Se não encontrar, procura no diretório do projeto
            if not credentials_path or not os.path.exists(credentials_path):
                project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
                credentials_path = os.path.join(project_root, "credentials.json")

            # Se encontrou o arquivo, configura e inicializa
            if credentials_path and os.path.exists(credentials_path):
                os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = credentials_path
                self.client = vision.ImageAnnotatorClient()
                print(f"✅ Google Vision API inicializado com: {credentials_path}")
                return True
        except Exception as e:
            print(f"⚠️  Aviso: Google Vision API não disponível: {str(e)}")
        return False

    def analyze(self, image: Image.Image) -> List[Dict]:
        """
        Analisa imagem para conteúdo impróprio.
        Se Google Vision está disponível, usa-o; caso contrário, usa heurísticas simples.
        """
        if self.use_google_vision:
            return self._analyze_with_google_vision(image)
        else:
            return self._analyze_with_heuristics(image)

    def _analyze_with_google_vision(self, image: Image.Image) -> List[Dict]:
        """Usa Google Vision API para análise de conteúdo seguro"""
        try:
            # Converter imagem para bytes
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format='JPEG')
            img_byte_arr.seek(0)

            # Chamar Safe Search Detection
            vision_image = vision.Image(content=img_byte_arr.getvalue())
            response = self.client.safe_search_detection(image=vision_image)
            safe_search = response.safe_search_annotation

            findings = []

            # Mapeamento de categorias
            categories = {
                "VIOLENCE": ("violence", safe_search.violence),
                "BLOOD": ("blood", safe_search.blood),
                "ADULT": ("adult", safe_search.adult),
                "EXPLICIT": ("explicit", safe_search.racy),
            }

            for category_name, (category_type, likelihood) in categories.items():
                # Converter likelihood para confiança (0-1)
                confidence = self._likelihood_to_confidence(likelihood)
                detected = likelihood >= 3  # POSSIBLE ou superior

                findings.append({
                    "category": category_type,
                    "confidence": confidence,
                    "detected": detected
                })

            return findings

        except Exception as e:
            print(f"Erro ao usar Google Vision API: {str(e)}")
            return self._analyze_with_heuristics(image)

    def _analyze_with_heuristics(self, image: Image.Image) -> List[Dict]:
        """
        Análise baseada em heurísticas melhorada.
        Detecta cores e padrões que podem indicar conteúdo sensível.
        """
        findings = []

        try:
            # Redimensionar para análise rápida
            small_img = image.resize((100, 100))

            if small_img.mode != 'RGB':
                small_img = small_img.convert('RGB')

            pixels = list(small_img.getdata())

            # Análise melhorada de sangue/violência
            # Sangue tem várias tonalidades: vermelho escuro, marrom, rosa
            red_pixels = 0
            dark_red_pixels = 0

            for r, g, b in pixels:
                # Vermelho puro (sangue fresco)
                if r > 120 and g < r - 40 and b < r - 40:
                    red_pixels += 1

                # Vermelho escuro/marrom (sangue coagulado)
                if (r > 100 and r > g and r > b and
                    abs(r - g) > 20 and abs(r - b) > 20):
                    dark_red_pixels += 1

            total_red = red_pixels + dark_red_pixels
            red_ratio = total_red / len(pixels) if pixels else 0

            # Detecção de violência/sangue com confiança melhorada
            violence_confidence = min(red_ratio * 3, 1.0)
            blood_confidence = min(red_ratio * 2.5, 1.0)

            findings.append({
                "category": "violence",
                "confidence": violence_confidence,
                "detected": red_ratio > 0.08  # Threshold mais sensível
            })

            findings.append({
                "category": "blood",
                "confidence": blood_confidence,
                "detected": red_ratio > 0.10  # Threshold mais sensível
            })

            # Conteúdo adulto: skin tones
            skin_tone_pixels = sum(
                1 for r, g, b in pixels
                if (r > 95 and g > 40 and b > 20 and
                    r > g and r > b and
                    abs(r - g) > 15)
            )
            skin_ratio = skin_tone_pixels / len(pixels) if pixels else 0

            findings.append({
                "category": "adult",
                "confidence": min(skin_ratio * 2, 1.0),
                "detected": skin_ratio > 0.40
            })

            findings.append({
                "category": "explicit",
                "confidence": min(skin_ratio * 1.5, 1.0),
                "detected": skin_ratio > 0.50
            })

        except Exception as e:
            print(f"Erro na análise heurística: {str(e)}")
            # Retornar valores padrão seguros
            findings = [
                {"category": cat, "confidence": 0.0, "detected": False}
                for cat in ["violence", "blood", "adult", "explicit"]
            ]

        return findings

    @staticmethod
    def _likelihood_to_confidence(likelihood) -> float:
        """
        Converte likelihood do Google Vision para confiança (0-1).

        Mapeamento:
        UNKNOWN (0) -> 0.0
        VERY_UNLIKELY (1) -> 0.1
        UNLIKELY (2) -> 0.3
        POSSIBLE (3) -> 0.6
        LIKELY (4) -> 0.8
        VERY_LIKELY (5) -> 1.0
        """
        likelihood_map = {
            0: 0.0,  # UNKNOWN
            1: 0.1,  # VERY_UNLIKELY
            2: 0.3,  # UNLIKELY
            3: 0.6,  # POSSIBLE
            4: 0.8,  # LIKELY
            5: 1.0,  # VERY_LIKELY
        }
        return likelihood_map.get(likelihood, 0.0)
