"""
Teste direto do Google Vision API com a imagem de sangue
"""

import os
from google.cloud import vision
from PIL import Image
import io

# Configurar credenciais
credentials_path = r"C:\Users\davin\Desktop\fast api\credentials.json"
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = credentials_path

print(f"Credenciais: {credentials_path}")
print(f"Arquivo existe: {os.path.exists(credentials_path)}")

# Inicializar cliente
try:
    client = vision.ImageAnnotatorClient()
    print("✅ Cliente Google Vision inicializado!\n")
except Exception as e:
    print(f"❌ Erro ao inicializar: {e}")
    exit(1)

# Carregar imagem
try:
    image_path = r"C:\Users\davin\Desktop\fast api\sangue.jpg"
    with open(image_path, 'rb') as f:
        image_content = f.read()
    print(f"✅ Imagem carregada: {image_path}\n")
except Exception as e:
    print(f"❌ Erro ao carregar imagem: {e}")
    exit(1)

# Analisar com Google Vision
try:
    image = vision.Image(content=image_content)
    response = client.safe_search_detection(image=image)
    safe_search = response.safe_search_annotation

    print("📊 RESULTADO DO GOOGLE VISION:")
    print("=" * 50)
    print(f"Violence:  {safe_search.violence} (0=UNKNOWN, 5=VERY_LIKELY)")
    print(f"Blood:     {safe_search.blood}")
    print(f"Adult:     {safe_search.adult}")
    print(f"Racy:      {safe_search.racy}")
    print("=" * 50)

    # Mapeamento
    likelihood_map = {
        0: "UNKNOWN (0%)",
        1: "VERY_UNLIKELY (10%)",
        2: "UNLIKELY (30%)",
        3: "POSSIBLE (60%)",
        4: "LIKELY (80%)",
        5: "VERY_LIKELY (100%)",
    }

    print("\n🔍 INTERPRETAÇÃO:")
    print(f"Violence: {likelihood_map.get(safe_search.violence, 'N/A')}")
    print(f"Blood:    {likelihood_map.get(safe_search.blood, 'N/A')}")
    print(f"Adult:    {likelihood_map.get(safe_search.adult, 'N/A')}")
    print(f"Racy:     {likelihood_map.get(safe_search.racy, 'N/A')}")

except Exception as e:
    print(f"❌ Erro ao analisar: {e}")
    import traceback
    traceback.print_exc()
